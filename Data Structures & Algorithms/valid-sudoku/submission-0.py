class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        ROWS  = len(board)
        COLS = len(board[0])

        # check rows

        rowSet = set()
        for r in range(ROWS):
            rowSet.clear()
            for c in range(COLS):
                if board[r][c] != ".":
                    if board[r][c] not in rowSet:
                        rowSet.add(board[r][c])
                    elif board[r][c] in rowSet:
                        return False

            

        

        # check cols

        colSet = set()
        for c in range(COLS):
            colSet.clear()
            for r in range(ROWS):
                if board[r][c] != ".":
                    if board[r][c] not in colSet:
                        colSet.add(board[r][c])
                    elif board[r][c] in colSet:
                        return False

        # check 3x3 squares
        squareSet = set()

        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                squareSet.clear()
                for i in range(box_r, box_r + 3):
                    for j in range(box_c, box_c + 3):
                        if board[i][j] != ".":
                            if board[i][j] in squareSet:
                                return False
                            squareSet.add(board[i][j])

        return True