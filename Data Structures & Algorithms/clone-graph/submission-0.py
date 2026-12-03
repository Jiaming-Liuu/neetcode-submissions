"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        hashmap = {}
        
        def dfs(node):
            if not node:
                return

            if node in hashmap:
                return hashmap[node]

            new_node = Node(node.val)
            hashmap[node] = new_node

            neighbors = node.neighbors
            clone_neighbors = []

            for neighbor in neighbors:
                if neighbor in hashmap:
                    clone_neighbors.append(hashmap[neighbor])
                else:
                    clone_neighbors.append(dfs(neighbor))
            
            hashmap[node].neighbors = clone_neighbors

            return hashmap[node]
        
        return dfs(node)