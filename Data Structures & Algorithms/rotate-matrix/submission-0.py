class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        for row in range(n):
            for col in range(row, n):
                temp = matrix[row][col]
                matrix[row][col] = matrix[col][row]
                matrix[col][row] = temp
        
        for row in range(n):
            start = 0
            end = n-1

            while start < end:
                temp = matrix[row][start]
                matrix[row][start] = matrix[row][end]
                matrix[row][end] = temp
                start+=1
                end-=1
            

                