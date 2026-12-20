class Solution:
    def maxArea(self, heights: list[int]) -> int:
        n = len(heights)
        l = 0
        r = n-1
        max_vol = 0
        while l < r:
            vol = min(heights[l], heights[r]) * (r-l)
            max_vol = max(vol, max_vol)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return max_vol

heights = [1,7,2,5,4,7,3,6]
q = Solution()
print(q.maxArea(heights))