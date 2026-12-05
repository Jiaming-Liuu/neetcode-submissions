class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        graph = {v:[] for v in range(n)}
        for e in edges:
            graph[e[0]].append(e[1])
            graph[e[1]].append(e[0])

        visited = set()
        
        def dfs(cur, parent):
            visited.add(cur)
            
            for child in graph[cur]:
                if child == parent:  # going back the edge we came from 
                    continue
                
                if child in visited: # cycle detected
                    return False
                
                if not dfs(child, cur):
                    return False
            
            return True
        
        return dfs(0, -1) and len(visited) == n