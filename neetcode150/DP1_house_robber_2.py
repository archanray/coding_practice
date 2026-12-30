class Solution:
    def runner(self, nums):
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        dp = [0] * (self.n-1)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2,self.n-1):
            dp[i] = max(dp[i-1], dp[i-2]+nums[i])
        return dp[-1]
    def rob(self, nums: list[int]) -> int:
        self.n = len(nums)
        if self.n == 1:
            return nums[0]
        return max(self.runner(nums[1:]), self.runner(nums[:self.n-1]))