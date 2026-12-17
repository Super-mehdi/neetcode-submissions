def checkRows(board):
    for row in board:
        seen = set()
        for elt in row:
            if elt != '.' and elt in seen:
                return False
            seen.add(elt)
    return True

def checkCols(board):
    for c in range(len(board[0])):
        seen = set()
        for r in range(len(board)):
            if board[r][c]!= '.' and board[r][c] in seen :
                return False
            seen.add(board[r][c])
    return True

def checkSubBoxes(board):
    for box_row in range(0,9,3):
        for box_col in range(0,9,3):
            subBox = [
                board[i][j]
                for i in range(box_row, box_row + 3)
                for j in range(box_col, box_col + 3)
            ]
            if containsDuplicates(subBox):
                return False
    return True

def containsDuplicates(l):
    cnt = defaultdict(int)
    for elt in l:
        if elt == '.':
            continue
        if cnt[elt] > 0 :
            return True
        cnt[elt] += 1
    return False


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return checkRows(board) and checkCols(board) and checkSubBoxes(board)



