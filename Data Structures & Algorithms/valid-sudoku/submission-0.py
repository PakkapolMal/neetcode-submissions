class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_unique = [[] for _ in range(9)]
        col_unique = [[] for _ in range(9)]
        sq_unique = [[] for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in row_unique[i] or board[i][j] in col_unique[j]:
                    return False
                sq_id = int(i/3)*3 + int(j/3)
                if board[i][j] in sq_unique[sq_id]:
                    return False
                row_unique[i].append(board[i][j])
                col_unique[j].append(board[i][j])
                sq_unique[sq_id].append(board[i][j])
        return True