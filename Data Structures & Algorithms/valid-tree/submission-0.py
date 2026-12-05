class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        graph = {v:[] for v in range(n)}
        for e in edges:
            graph[e[0]].append(e[1])
            graph[e[1]].append(e[0])
        
        visiting = set()

        def dfs(cur, parent):
            if cur in visiting:
                return False

            if graph[cur] == []:
                return True
            
            visiting.add(cur)
            for node in graph[cur]:
                if node == parent:
                    continue
                
                if not dfs(node, cur):
                    return False

            visiting.remove(cur)
            graph[cur] = []

            return True

        return dfs(0, -1)