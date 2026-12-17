import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones) # creates a min heap (- so max heap)
        while len(stones) > 1:
            x = stones[0]
            heapq.heappop(stones)
            y = stones[0]
            heapq.heappop(stones)
            if x == y:
                continue
            new_y = x-y
            heapq.heappush(stones, new_y)
        if stones:
            return -stones[0] 
        else:
            return 0
q = Solution()
stones = [1,2]
print(q.lastStoneWeight(stones))