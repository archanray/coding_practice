class Solution:
    def missingNumberXOR(self, nums: list[int]) -> int:
        n = len(nums)
        result = n
        for i in range(n):
            result = result ^ (i^ nums[i])
        return result
    def missingNumber(self, nums):
        n = len(nums)
        result = n
        for i in range(n):
            result += i - nums[i]
        return result
