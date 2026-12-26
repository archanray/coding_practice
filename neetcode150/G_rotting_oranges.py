from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q = deque()
        fresh = 0
        time = 0
        directions = [[0,1], [1,0], [0,-1], [-1,0]]

        m, n = len(grid), len(grid[0])
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r,c))
        
        while fresh > 0 and q:
            length = len(q)
            for i in range(length):
                r,c = q.popleft()

                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if row >= 0 and col >= 0 and row < m and col < n and grid[row][col] == 1:
                        grid[row][col] = 2
                        q.append((row, col))
                        fresh -=1
            time += 1
        return time if fresh == 0 else -1