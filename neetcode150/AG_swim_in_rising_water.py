import heapq
class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        N = len(grid)
        visit = set()
        min_height = [[grid[0][0], 0, 0]]
        directions = [[0,1], [1,0], [0,-1], [-1,0]]
        visit.add((0,0))

        while min_height:
            time, row, col = heapq.heappop(min_height)
            if row == N-1 and col == N-1:
                return time
            for dRow, dCol in directions:
                neiRow, neiCol = row+dRow, col+dCol
                if neiRow < 0 or neiCol < 0 or neiRow == N or neiCol == N or (neiRow, neiCol) in visit:
                    continue
                visit.add((neiRow, neiCol))
                heapq.heappush(min_height, [max(time, grid[neiRow][neiCol]), neiRow, neiCol])