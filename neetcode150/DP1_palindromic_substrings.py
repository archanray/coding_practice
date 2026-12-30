class Solution:
    def manacher(self, s):
        t = "#"+"#".join(s)+"#"
        n = len(t)
        dp = [0] * n
        l, r = 0, 0
        for i in range(n):
            if i < r:
                dp[i] = min( r-i, dp[l + (r-i)])
            else:
                dp[i] = 0
            while i + dp[i] + 1 < n and i - dp[i] - 1 >= 0 and t[i + dp[i] + 1] == t[i - dp[i] - 1]:
                dp[i] += 1
            while i + dp[i] > r:
                l, r = i - dp[i], i+dp[i]
        return dp

    def countSubstrings(self, s: str) -> int:
        dp = self.manacher(s)
        result = 0
        for i in dp:
            result += (i + 1) // 2
        return result