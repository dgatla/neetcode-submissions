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
                
                # find the nearest top(i // 3) and nearest left (j // 3) for every i // 3 we cross 3 square = 3 * 9 elements 
                # for every j // 3 we cross 1 square - 9 elements. The entire big square is divided into 81 elements.
                # so now we have to // 9 to find in which part does this belong to? 
                idx = ((i // 3) * 27 + (j // 3) * 9) // 9
                if board[i][j] in s[idx]:
                    return False
                
                r[i].add(board[i][j])
                c[j].add(board[i][j])
                s[idx].add(board[i][j])
        
        return True
