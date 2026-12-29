import torch
import torch.distributed as dist
import torch.multiprocessing as mp

def point_to_point(rank, world_size):
    """
    This follows single program multiple data programming model.
    Every process executes the same python script, and its rank determines
    which instructions it executes.
    
    Suppose we want to send n bytes from one process to another.
    Communication time is: T(n) = a + bn, 
    where a is cost of initiating messege, and b is cost of transmitting one byte.
    1/b is the badwidth (basically byte per second).
    
    If both send at first, there can be a deadlock:
    rank 0 waits for 1 to receive, and rank 1 waits for 0 to receive.
    """
    assert world_size == 2
    
    if rank == 0:
        tensor = torch.arange(4, dtype=torch.float32)
        dist.send(tensor, dst=1)
        dist.recv(tensor, src=1)
        print(tensor)
    elif rank == 1:
        tensor = torch.empty(4)
        dist.recv(tensor, src=0)
        dist.send(tensor.mul_(2), dst=0)

def naive_allreduce(tensor, rank, world_size):
    """
    reduction is whenever the non zero rank sends the info over to the 0
    so for a world size of p:
    there are 1 reductions, 1 broadcast, all broadcasts by rank 0,
    each of reductions and broadcast consist of p-1 messages
    total messages: 2(p-1)
    total communication time: 2(p-1)(a+bn)
    """
    
    if rank == 0:
        received = torch.empty_like(tensor)
        for idx in range(1, world_size):
            dist.recv(received, src = idx)
            tensor += received
        for idx in range(1, world_size):
            dist.send(tensor, dst = idx)
    elif rank > 0:
        dist.send(tensor, dst = 0)
        dist.recv(tensor, src = 0)

def tree_allreduce(tensor, rank, world_size):
    """
    Communication rounds: 2 * ceil(log2(p))
    Total messages: 2 * (p-1)
    Aggregate bytes transmitted: 2 * (p-1) * n
    
    Communication time:
        T_tree = 2 * ceil(log2(p))(a + bn) 
    -- the first part is latency and second is called the bandwidth.
    
    Speed up over naive all reduce:
        S = (p-1) / ceil(log2(p))
    
    Auxillary space per process: O(n), the buffer.
    """
    assert world_size > 0

    buffer = torch.empty_like(tensor)

    # Phase 1: Reduce
    step = 1
    while step < world_size:
        if rank % (2 * step) == 0 and rank+step < world_size:
            dist.recv(buffer, src = rank+step)
            tensor += buffer
        elif rank % (2*step) == step:
            dist.send(tensor, dst = rank-step)
        step *= 2
    
    # Phase 2: Broadcast
    step //= 2
    while step >= 1:
        if rank % (2 * step) == 0 and rank+step < world_size:
            dist.send(tensor, dst = rank+step)
        elif rank % (2*step) == step:
            dist.recv(tensor, src = rank-step)
        step //= 2
        
def ring_exchange(send_tensor, recv_tensor, rank, world_size):
    """
    A nonm-blocking send may still be reading from tensor
    So use a buffer to avoid mismatch as receive starts writing it, 
    creating a race condition
    
    total time:
        T = max_{i in [p]} T_i = a + bn 
    """
    # return the tensor received from the left neighbor
    assert world_size >= 2
    
    buffer = torch.empty_like(recv_tensor)
    send_req = dist.isend(send_tensor, dst = (rank+1) % world_size)
    recv_req = dist.irecv(buffer, src = (rank-1) % world_size)
    
    send_req.wait()
    recv_req.wait()
    return buffer

def ring_reduce_scatter(tensor, rank, world_size):
    """
    After p-1 rounds:
        final iter has s = p-2, 
        so recv(r, p-2) = (r-(p-2)-1) mod p 
        = (r-p+1)mod p = (r+1) mod p
        i.e., rank r has fully reduced (r+1) mod p chunk
    
    bytes sent per rank:
        one chunk is ceil(n/p) per round. For p-1 rounds
        V_sent = (p-1) ceil(n/p)
        Same volume is received
    
    aggregate communication volume:
        V_add = p(p-1)ceil(n/p)
    
    communication time:
        T_RS = (p-1)(a+b*ceil(n/p))
    """
    
    assert tensor.ndim == 1
    assert tensor.numel() >= world_size

    # chunks = list(tensor.chunk(world_size))
    chunks = list(torch.tensor_split(tensor, world_size))

    for step in range(world_size - 1):
        send_idx = (rank-step) % world_size
        recv_idx = (rank-step-1) % world_size

        received = ring_exchange(
            chunks[send_idx], chunks[recv_idx], rank, world_size
        )
        chunks[recv_idx] += received
    return chunks

def ring_allgather(chunks, rank, world_size):

    for step in range(world_size - 1):
        send_idx = (rank+1-step) % world_size
        recv_idx = (rank-step) % world_size

        received = ring_exchange(
            chunks[send_idx],  chunks[recv_idx], rank, world_size
        )
        chunks[recv_idx].copy_(received)
    return chunks

def ring_allreduce(tensor, rank, world_size):
    """
    Communication time:
        T_ring = 2(p-1)a + 2(p-1)bn/p
    """
    chunks = ring_reduce_scatter(tensor, rank, world_size)
    ring_allgather(chunks, rank, world_size)

def naive_alltoall(tensor, rank, world_size):
    """
    Communication complexity for p processes and n bytes
    total messages: p(p-1) sends p(p-1) receives
    bytes sent per rank: So a total of (p-1)n/p sent bytes
    aggregate bytes transmitted: n(p-1)
    to reduce to p-1 rounds: 
        for each round s in [p-1], 
            send (r+s) mod p to (r+s) mod p
            receive (r-s)mod p into (r-s) mod p chunk
            
        so every process has one sender and one receiver per round.
    
    All to all complexity:
        T_a = p(p-1)(a+b n/p)
    """
    
    assert tensor.ndim == 1
    assert tensor.numel() % world_size == 0

    input_chunks = list(tensor.chunk(world_size))

    output = torch.empty_like(tensor)
    output_chunks = list(output.chunk(world_size))

    for src in range(world_size):
        if rank == src:
            output_chunks[rank].copy_(input_chunks[rank])
            
            for dst in range(world_size):
                if dst != rank:
                    dist.send(input_chunks[dst], dst=dst)
        else:
            dist.recv(output_chunks[src], src=src)

    return output

def pairwise_alltoall(tensor, rank, world_size):
    """
    Total communication time:
        T_p = (p-1)(a+bn/p) assuming simultaneous full duplex comms
    Speedup of A2A: 
        S = T_a / T_p = p
    Cpompared to rind reduceScatter:
        S = 1
    """
    
    assert tensor.ndim == 1
    assert tensor.numel() % world_size == 0

    input_chunks = list(tensor.chunk(world_size))

    output = torch.empty_like(tensor)
    output_chunks = list(output.chunk(world_size))

    # Local copy
    output_chunks[rank].copy_(input_chunks[rank])

    for step in range(1, world_size):
        send_idx = (rank+step) % world_size
        receive_idx = (rank-step) % world_size
        send_req = dist.isend(input_chunks[send_idx], dst = send_idx)
        recv_req = dist.irecv(output_chunks[receive_idx], src = receive_idx)
        
        send_req.wait()
        recv_req.wait()
    return output

def worker(rank, world_size, exercise):
    dist.init_process_group(
        backend="gloo",
        init_method="tcp://127.0.0.1:29500?use_libuv=0",
        rank=rank,
        world_size=world_size,
    )

    # exercise 1: implement point to point
    if exercise == 1:
        point_to_point(rank, world_size)
    
    # exercise 2: implement all reduce naively
    # exercise 3: implement tree reduce
    if exercise in (2,3):
        tensor = torch.full((4,), rank + 1, dtype=torch.float32)
        if exercise == 2:
            naive_allreduce(tensor, rank, world_size)
        else:
            tree_allreduce(tensor, rank, world_size)
        expected = world_size * (world_size + 1) / 2
        assert torch.all(tensor == expected)
        print(f"Rank {rank}: {tensor}")
    
    # exercise 4: implement ring exchange
    if exercise == 4:
        tensor = torch.full((4,), rank + 1, dtype=torch.float32)
        received = ring_exchange(tensor, tensor, rank, world_size)
        print(f"Rank {rank}: {received}")
        
    # exercise 5: implement ring reduce scatter
    if exercise == 5:
        tensor = torch.arange(8, dtype=torch.float32) + 10 * rank
        chunks = ring_reduce_scatter(tensor, rank, world_size)
        print(f"Rank {rank}: {chunks}")
    
    # exercise 6: use full ring aall reduce
    if exercise == 6:
        tensor = torch.arange(17, dtype=torch.float32) + 10 * rank
        reference = tensor.clone()
        ring_allreduce(tensor, rank, world_size)
        dist.all_reduce(reference, op=dist.ReduceOp.SUM)
        torch.testing.assert_close(tensor, reference)

        print(f"Rank {rank}: {tensor}")
    
    if exercise == 7:
        tensor = torch.arange(
            2 * world_size, dtype=torch.float32
        ) + 10 * rank

        output = naive_alltoall(tensor, rank, world_size)

        reference = torch.empty_like(tensor)
        dist.all_to_all_single(reference, tensor)

        torch.testing.assert_close(output, reference)

        print(f"Rank {rank}: {output}")

    dist.destroy_process_group()


if __name__ == "__main__":
    world_size = 4
    exercise = 7
    mp.spawn(worker, args=(world_size,exercise), nprocs=world_size)
    
    """
    Question:
    Model params = 7B, 8 GPUs, BF16 grad prec, 100 GB/s bandwidth/ GPU,
    10 mu s latency, 200 ms forward+backward computation per step,
    DDP distributed strategy, Rind allReduce collective.
    
    Assume one gradient synchronization per training step, a single communication bucket, and initially no computation–communication overlap.
    
    my comments:
    since DDP, all GPU holds the model completely.
    Since each gpu computes gradient independently, and BF16 2 bytes, we have 7x2 GB = 14 GB
    Chunk size is n/p = 14/8 = 1.75 GB.
    
    Questions:
    1. How many bytes of gradients does each GPU hold? 14GB
    2. How many bytes does each GPU transmit during AllReduce? Each phase executes p-1 rounds. So a total of 2(p-1)n/p = 24.5 GB
    3. What is the total AllReduce time? 2(p-1)(a+bn/p), latency is 2(p-1)a and rest is bandwidth. 245.14 ms.
    4. What percentage of the training step is spent communicating? 245.14 / 200 ms + 245.14
    5. Assuming perfect computation–communication overlap is possible, what is the theoretical minimum step time? max(T_comm, T_comp) = 245.14 ms.
    6. Would doubling the number of GPUs to 16 necessarily improve training throughput? No. as p increases 4 also increases. 
    """
    