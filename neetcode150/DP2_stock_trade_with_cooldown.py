class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [[0]*2 for _ in range(n+1)]
        
        for i in range(n-1,-1,-1):
            for buying in [True, False]:
                if buying:
                    if i+ 1 < n:
                        buy = dp[i+1][False] - prices[i]
                    else:
                        buy = -prices[i]
                    if i + 1 < n:
                        cooldown = dp[i+1][True]
                    else:
                        cooldown = 0
                    dp[i][1] = max(buy, cooldown)
                else:
                    if i+2 < n:
                        sell = dp[i+2][True] + prices[i]
                    else:
                        sell = prices[i]
                    if i+1 < n:
                        cooldown = dp[i+1][False]
                    else:
                        cooldown = 0
                    dp[i][0] = max(sell, cooldown)
        return dp[0][1]
        