from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: list[list[int]]) -> None:
        m, n = len(grid), len(grid[0])
        visit  = set()
        q = deque()

        def add_cells(r, c):
            if (min(r,c) < 0 or r == m or c == n or (r, c) in visit or grid[r][c] == -1):
                return
            visit.add((r,c))
            q.append([r,c])

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append([i,j])
                    visit.add((i,j))
        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                add_cells(r+1,c)
                add_cells(r-1,c)
                add_cells(r,c+1)
                add_cells(r,c-1)
            dist+= 1