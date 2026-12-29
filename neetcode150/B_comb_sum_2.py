class Solution:
    def dfs(self, i, path, total):
        if total == self.target:
            self.result.append(path.copy())
            return
        for j in range(i, len(self.candidates)):
            if j > i and self.candidates[j] == self.candidates[j-1]:
                continue
            if total + self.candidates[j] > self.target:
                break
            
            path.append(self.candidates[j])
            self.dfs(j+1, path, total+self.candidates[j])
            path.pop()
            
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        self.candidates = candidates
        self.candidates.sort()
        self.target = target
        self.result = []
        self.dfs(0, [], 0)
        return self.result

candidates = [9,2,2,4,6,1,5]
target = 8
q = Solution()
print(q.combinationSum2(candidates, target))