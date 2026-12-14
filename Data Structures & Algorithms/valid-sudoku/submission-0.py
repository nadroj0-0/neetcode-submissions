class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        x=len(board) 
        boxes = [[set() for _ in range(x//3)] for _ in range(x//3)]
        col = [set() for _ in range(x)]
        for i in range(x) :
            row = set()
            for j in range(x) :
                if board[i][j] == '.' :
                    continue
                if (board[i][j] in row) or (board[i][j] in col[j]) or (board[i][j] in boxes[i//3][j//3]) :
                    return False
                row.add(board[i][j])
                col[j].add(board[i][j])
                boxes[i//3][j//3].add(board[i][j])
        return True
            
