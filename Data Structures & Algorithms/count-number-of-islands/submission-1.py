class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        c, r = len(grid), len(grid[0])
        visited = [[False] * r for _ in range(c)]
        result = 0

        def sink(i, j):
            if i < 0 or j < 0 or i >= c or j >= r or grid[i][j] != '1' or visited[i][j]:
                return

            visited[i][j] = True

            sink(i + 1, j)
            sink(i - 1, j)
            sink(i, j + 1)
            sink(i, j - 1)
        
        for i in range(c):
            for j in range(r):
                if grid[i][j] == '1' and not visited[i][j]:
                    result += 1
                    sink(i, j)
        
        return result