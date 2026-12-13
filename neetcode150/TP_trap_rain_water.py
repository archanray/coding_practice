class Solution:
    def trap(self, height: list[int]) -> int:
        """
        use prefix and suffix for left and right arrays to measure
        prefix max and suffix max at each position. 
        Then use the formula: min(prefix i, suffix i) - height i
        to measure total water that can be held in position i.
        """
        n = len(height)
        if n == 0:
            return 0
        prefix = [0] * n
        suffix = [0] * n
        max_l = 0
        max_r = 0
        for i in range(1, n):
            max_l = max(max_l, height[i-1])
            prefix[i] = max_l
        for i in range(n-2, -1, -1):
            max_r = max(max_r, height[i+1])
            suffix[i] = max_r
            
        volume = 0
        for i in range(n):
            volume += max(min(prefix[i], suffix[i]) - height[i], 0)
        return volume

if __name__ == "__main__":
    q = Solution()
    height = []
    print(q.trap(height))