class Solution:
    def manacher(self, s):
        t = "#"+"#".join(s)+"#"
        n = len(t)
        dp = [0] * (n)
        l, r = 0, 0
        for i in range(n):
            if i < r:
                dp[i] = min( r-i, dp[ l + (r-i) ] )
            else:
                dp[i] = 0
            while i + dp[i] + 1 < n and i - dp[i] - 1 >= 0 and t[i + dp[i] + 1] == t[i - dp[i] - 1]:
                dp[i] += 1
            if i + dp[i] > r:
                l, r = i - dp[i], i + dp[i]
        return dp
    def longestPalindrome(self, s: str) -> str:
        dp = self.manacher(s)
        result_length, center_idx = max((v, i) for i, v in enumerate(dp))
        result_idx = (center_idx - result_length) // 2
        return s[result_idx:result_idx+result_length]