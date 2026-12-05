class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}

        def dfs(i, j):
            if i == len(text1) or j == len(text2):  # reach the end of one string
                return 0
            
            if (i, j) in memo:  # already cached
                return memo[(i, j)]
            
            if text1[i] == text2[j]:
                memo[(i, j)] = 1 + dfs(i + 1, j + 1)  # continue to find LCS between text1[i+1:] and text2[j+1:]
            else:
                # find LCS between (text1[i+1:] and text2[:]) or (text1[i:] and text2[j+1:])
                memo[(i, j)] = max(dfs(i + 1, j), dfs(i, j + 1))
            
            return memo[(i, j)]
        
        return dfs(0, 0)