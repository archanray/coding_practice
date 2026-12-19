class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n+1))
        self.size = [1] * (n+1)

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)
        if pu == pv:
            return False
        if self.size[pu] >= self.size[pv]:
            self.size[pu] += self.size[pv]
            self.parent[pv] = pu
        else:
            self.size[pv] += self.size[pu]
            self.parent[pu] = pv
        return True

    def getSize(self, node):
        parent = self.find(node)
        return self.size[parent]

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        area = 0
        m, n = len(grid), len(grid[0])
        UF = UnionFind(m*n)
        directions = [(1,0), (0,1), (-1,0), (0,-1)]

        def index(r, c):
            return r*n + c

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    for dr, dc in directions:
                        nr, nc = r+dr, c+dc
                        if (nr < 0 or nc < 0 or nr >= m or nc >= n or grid[nr][nc] == 0):
                            continue
                        UF.union(index(r,c), index(nr, nc))
                    area = max(area, UF.getSize(index(r,c)))
        return area