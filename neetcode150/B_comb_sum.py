class Solution:
    def dfs(self, i, current, total):
        if total == self.target:
            self.result.append(current.copy())
            return
        if i >= len(self.nums) or total > self.target:
            return
        current.append(self.nums[i])
        self.dfs(i, current, total+self.nums[i])
        current.pop()
        self.dfs(i+1, current, total)
        
    def combinationSum(self, nums: list[int], target: int) -> list[list[int]]:
        self.nums = nums
        self.target = target
        self.result = []
        self.dfs(0, [], 0)
        return self.result

nums = [3]
target = 5
q = Solution()
print(q.combinationSum(nums, target))