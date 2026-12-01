class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        m, n = len(board), len(board[0])
        result = []
        for word in words:

            def dfs(r, c, i):
                if i == len(word):
                    return True

                if (r < 0 or c < 0 or r >= m or c >= n or board[r][c] != word[i] or board[r][c] == '#'):
                    return False
                
                board[r][c] = '#'
                res = (dfs(r + 1, c, i + 1) or
                      dfs(r - 1, c, i + 1) or
                      dfs(r, c + 1, i + 1) or
                      dfs(r, c - 1, i + 1))
                board[r][c] = word[i]

                return res
        
            for i in range(m):
                for j in range(n):
                    if dfs(i, j, 0):
                        result.append(word)
        
        return result