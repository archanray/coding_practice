class Solution:
    def DP1(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]

        for i in range(1,n):
            dp[i] = max(nums[i], dp[i-1]+nums[i])
        return max(dp)
    def maxSubArray(self, nums):
        maxSub, curSum = nums[0], 0
        n = len(nums)
        for i in range(n):
            if curSum < 0:
                curSum = 0
            curSum += nums[i]
            maxSub = max(maxSub, curSum)
        return maxSub
