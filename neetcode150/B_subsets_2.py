class Solution:
    def backtrack(self, idx, subset):
        self.result.append(subset[::])
        for i in range(idx, self.n):
            if i > idx and self.nums[i] == self.nums[i-1]:
                continue
            subset.append(self.nums[i])
            self.backtrack(i+1, subset)
            subset.pop()
        
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        self.nums = nums
        self.n = len(nums)
        self.nums.sort()
        self.result = []
        self.backtrack(0,[])
        return self.result

nums = [7,7]
q =Solution()
print(q.subsetsWithDup(nums))