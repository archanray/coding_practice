import heapq

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        max_heap = [-n for n in nums]
        heapq.heapify(max_heap)
        self.max_heap = max_heap
        self.k = k
        
    def add(self, val: int) -> int:
        # insert the value
        heapq.heappush(self.max_heap, -val)
        
        if len(self.max_heap) < self.k:
            return
        
        candidates = [(self.max_heap[0], 0)] # top element in heap
        n = len(self.max_heap)
        for i in range(self.k - 1):
            _, idx = heapq.heappop(candidates)
            left = 2*idx + 1
            right = 2*idx + 2
            
            if left < n:
                heapq.heappush(candidates, (self.max_heap[left], left))
            if right < n:
                heapq.heappush(candidates, (self.max_heap[right], right))
        return -candidates[0][0]

q = KthLargest(3, [])
print(q.add(3), q.add(5), q.add(6), q.add(7), q.add(8))
