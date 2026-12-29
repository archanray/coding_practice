class Solution:
    def backtrack(self, idx, subset):
        self.result.append(subset[::])
        for i in range(idx, self.n):
            subset.append(self.nums[i])
            self.backtrack(i+1, subset)
            subset.pop()
            
    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.nums = nums
        self.n = len(nums)
        self.result = []
        self.backtrack(0, [])
        return self.result

nums = [1]
q = Solution()
print(q.subsets(nums))