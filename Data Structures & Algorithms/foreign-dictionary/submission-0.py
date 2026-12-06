class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = {c:set() for w in words for c in w}

        for i in range(len(words) - 1): 
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""

            for j in range(min_len):
                if w1[j] != w2[j]:
                    graph[w1[j]].add(w2[j])
                    break

        visited = {}
        res = []

        def dfs(char):
            if char in visited:
                return visited[char]
            
            visited[char] = True

            for neighbor in graph[char]:
                if dfs(neighbor):
                    return True
            
            visited[char] = False
            res.append(char)
        
        for char in graph:
            if dfs(char):
                return ''
        
        res.reverse()
        return ''.join(res)