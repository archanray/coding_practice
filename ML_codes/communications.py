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
    
    If both send at first, there is a deadlock:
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
    pass

def naive_allreduce(tensor, rank, world_size):
    """
    reduction is whenever the non zero rank sends the info over to the 0
    so for a world size of 4:
    there are 3 reductions, 3 broadcasts, all broadcasts by rank 0
    total messages: 6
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
    pass

def worker(rank, world_size):
    dist.init_process_group(
        backend="gloo",
        init_method="tcp://127.0.0.1:29500?use_libuv=0",
        rank=rank,
        world_size=world_size,
    )

    # exercise 1: implement point to point
    # point_to_point(rank, world_size)
    
    # exercise 2: implement all reduce naively
    tensor = torch.full((4,), rank + 1, dtype=torch.float32)
    naive_allreduce(tensor, rank, world_size)
    expected = world_size * (world_size + 1) / 2
    assert torch.all(tensor == expected)
    print(f"Rank {rank}: {tensor}")
    

    dist.destroy_process_group()


if __name__ == "__main__":
    world_size = 4
    mp.spawn(worker, args=(world_size,), nprocs=world_size)
    
    