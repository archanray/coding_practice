class Solution:
    def backtrack(self, permutation, nums, pick):
        if len(permutation) == len(nums):
            self.result.append(permutation[:])
            return
        for i in range(len(nums)):
            if not pick[i]:
                permutation.append(nums[i])
                pick[i] = True
                self.backtrack(permutation, nums, pick)
                permutation.pop()
                pick[i] = False
            
    def permute(self, nums: list[int]) -> list[list[int]]:
        self.result = []
        self.backtrack([], nums, [False]*len(nums))
        return self.result

nums = [7]
q = Solution()
print(q.permute(nums))