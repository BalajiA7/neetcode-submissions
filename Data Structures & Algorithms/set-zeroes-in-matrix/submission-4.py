class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n , m = len(matrix), len(matrix[0])
        firstRow = any(matrix[0][j] == 0 for j in range(m))
        firstCol = any(matrix[i][0] == 0 for i in range(n))

        # Mark rows and columns
        for i in range(1, n):
            for j in range(1, m):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        
        # set inner cells to zero
        for i in range(1,n):
            for j in range(1, m):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                        matrix[i][j] = 0
        
        # Set first row and first col
        if firstRow:
            for j in range(m):
                matrix[0][j] = 0
        
        if firstCol:
            for i in range(n):
                matrix[i][0] = 0


                           


        