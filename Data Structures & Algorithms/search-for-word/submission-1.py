class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n, m = len(board), len(board[0])

        def dfs(r, c, i):
            if i == len(word): # found match
                return True

            if (r < 0 or c < 0 or r >= n or c >= m or  # out of bound
                board[r][c] != word[i] or              # no match         
                board[r][c] == '#'):                   # used
                return False
            
            board[r][c] = '#'                          # mark as used
            res = (dfs(r + 1, c, i + 1) or
                   dfs(r - 1, c, i + 1) or
                   dfs(r, c + 1, i + 1) or
                   dfs(r, c - 1, i + 1))
            board[r][c] = word[i]                      # restore

            return res
        
        for i in range(n):
            for j in range(m):
                if dfs(i, j, 0):
                    return True
        
        return False