import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        """
        only going to keep k elements this time.
        """
        min_heap = []
        heapq.heapify(min_heap)

        n = len(nums)
        for i in range(n):
            cur_val = nums[i]
            if len(min_heap) > k-1:
                if min_heap[0] < cur_val:
                    heapq.heappop(min_heap)
                    heapq.heappush(min_heap, cur_val)
                else:
                    continue
            else:
                heapq.heappush(min_heap, cur_val)
            
        return min_heap[0]

nums = [2,3,1,1,5,5,4]
k = 3
q = Solution()
print(q.findKthLargest(nums, k))