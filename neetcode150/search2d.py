class Solution:
    def convertTo2Dindex(self, flat_index: int) -> list[int]:
        """
        Given a 5x4 grid and the number 14
        row_id = (14/4).__ceil__() = 4
        col_id = 4 - (14 - row_id*4) = 4-(12-12) = 2
        """
        # print(flat_index, self.m, self.n)
        flat_index += 1
        assert flat_index <= self.m*self.n
        
        if flat_index % self.n == 0:
            row_id = flat_index // self.n - 1
        else:
            row_id = flat_index // self.n

        if flat_index % self.n == 0:
            col_id = self.n - 1
        else:
            col_id = flat_index % self.n - 1

        return [row_id, col_id]

    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        """
        search in a 2D matrix with non-decreasing rows, and next element always more.
        Idea 1. sequential search. O(n^2)
        Idea 2. Given any index a, convert to an equivalent 2-d coordinate. Now run binary search
        in the flattened index, and check. Time O((mn)(log mn))
        """
        self.m = len(matrix)
        self.n = len(matrix[0])
        total_len = self.m * self.n

        if total_len == 1:
            if matrix[0][0] == target:
                return True
            else:
                return False

        left = 0
        right = total_len

        while left < right:
            middle = left + ((right-left)//2)
            row, col = self.convertTo2Dindex(middle)
            print(middle, row, col)
            if matrix[row][col] == target:
                return True

            if matrix[row][col] > target:
                right = middle
            else:
                left = middle+1
        return False

    def staircaseSearch(self, matrix, target):
        """
        O(m+n)
        """
        m, n = len(matrix), len(matrix[0])
        r, c = 0, n-1
        while r < m and c >= 0:
            if matrix[r][c] > target:
                c -= 1
            elif matrix[r][c] < target:
                r += 1
            else:
                return True
        return False


q = Solution()
matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
target = 3
print(q.staircaseSearch(matrix, target))

