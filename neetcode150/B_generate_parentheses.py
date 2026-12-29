class Solution:
    def backtrack(self, open, closed):
        if open == closed == self.n:
            self.result.append("".join(self.stack))
            return
        if open < self.n:
            self.stack.append("(")
            self.backtrack(open+1, closed)
            self.stack.pop()
        if closed < open:
            self.stack.append(")")
            self.backtrack(open, closed+1)
            self.stack.pop()
    def generateParenthesis(self, n: int) -> list[str]:
        self.stack = []
        self.n = n
        self.result = []
        self.backtrack(0, 0)
        return self.result

n = 3
q = Solution()
print(q.generateParenthesis(n))