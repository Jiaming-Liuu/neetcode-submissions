class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {i:[] for i in range(n)}
        visited = set()
        result = 0

        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        def dfs(node):
            if node in visited:
                return 
            
            visited.add(node)
            for next_node in graph[node]:
                dfs(next_node)
            
        for i in range(n):
            if i not in visited:
                result += 1
                dfs(i)
    
        return result