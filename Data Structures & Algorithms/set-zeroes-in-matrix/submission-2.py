class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix),len(matrix[0])
        buff = set()

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    buff.add((r,c))
        for (r,c) in buff:
            for i in range(ROWS):
                matrix[i][c]=0
            for j in range(COLS):
                matrix[r][j]=0
        