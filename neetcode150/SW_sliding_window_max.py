import heapq

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        """ 
        will use headp for this
        the heap will need to trace both max val and index.
        """
        if len(nums) < k:
            maxval = -float("inf")
            for i in nums:
                maxval = max(maxval, i)
            return [maxval]

        max_heap = []
        n = len(nums)
        for i in range(k):
            heapq.heappush(max_heap, (-nums[i], i))
        l = 0
        r = k-1
        max_vals = [0] * (n-k+1)
        for i in range(n-k+1):
            # print(i, l, r)
            top_val, top_index = -max_heap[0][0], max_heap[0][1]
            # print("HERE:", top_index, l, max_heap)
            if top_index < l:
                while top_index < l:
                    heapq.heappop(max_heap)
                    top_val, top_index = -max_heap[0][0], max_heap[0][1]
                    # print(top_val, top_index)
            max_vals[i] = -max_heap[0][0]
            l += 1
            r += 1
            if r < n:
                heapq.heappush(max_heap, (-nums[r], r))
            # print(max_vals, max_heap)
        return max_vals

if __name__ == "__main__":
    q = Solution()
    nums = [1,-1]
    k = 1
    print(q.maxSlidingWindow(nums, k))