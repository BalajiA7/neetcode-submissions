class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        rowStart, rowEnd = 0, len(matrix)-1
        colStart, colEnd = 0, len(matrix[0])-1
        res = []

        while rowStart <= rowEnd and colStart <= colEnd:
            # print first row
            for i in range(colStart, colEnd+1):
                res.append(matrix[rowStart][i])
            rowStart+=1
            
            # print last col
            for i in range(rowStart, rowEnd+1):
                res.append(matrix[i][colEnd])
            colEnd-=1
            
            # print last row
            if rowStart <= rowEnd:
                for i in range(colEnd, colStart-1, -1):
                    res.append(matrix[rowEnd][i])
                rowEnd-=1
            
            # print first col
            if colStart <= colEnd:
                for i in range(rowEnd, rowStart-1, -1):
                    print(res.append(matrix[i][colStart]))
                colStart+=1

            print(rowStart, rowEnd, colStart, colEnd)
        
        return res
