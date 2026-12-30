class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        s = [set() for _ in range(9)]
        r, c = [set() for _ in range(9)], [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in r[i] or board[i][j] in c[j]:
                    return False
                
                idx = ((i // 3) * 27 + (j // 3) * 9) // 9
                if board[i][j] in s[idx]:
                    print(i, j, idx)
                    return False
                
                r[i].add(board[i][j])
                c[j].add(board[i][j])
                s[idx].add(board[i][j])
        
        return True
