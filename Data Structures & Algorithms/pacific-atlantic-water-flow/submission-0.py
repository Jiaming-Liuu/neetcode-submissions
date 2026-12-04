class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        result = []
        r, c = len(heights), len(heights[0])
        p_visited = [[False] * c for _ in range(r)]
        a_visited = [[False] * c for _ in range(r)]

        def dfs(i, j, pacific):
            if i < 0 or j < 0 or i >= r or j >= c:
                return
            
            if pacific and p_visited[i][j] == True:
                return
            if not pacific and a_visited[i][j] == True:
                return
            
            if pacific:
                p_visited[i][j] = True
            else:
                a_visited[i][j] = True
            
            if i + 1 < r and heights[i + 1][j] >= heights[i][j]:
                dfs(i + 1, j, pacific)
            if i - 1 >= 0 and heights[i - 1][j] >= heights[i][j]:
                dfs(i - 1, j, pacific)
            if j + 1 < c and heights[i][j + 1] >= heights[i][j]:
                dfs(i, j + 1, pacific)
            if j - 1 >= 0 and heights[i][j - 1] >= heights[i][j]:
                dfs(i, j - 1, pacific)
        
        for o in range(r):
            dfs(o, 0, True)
            dfs(o, c - 1, False)
        
        for o in range(c):
            dfs(0, o, True)
            dfs(r - 1, o, False)
        
        for i in range(r):
            for j in range(c):
                if p_visited[i][j] and a_visited[i][j]:
                    result.append([i, j])
        
        return result