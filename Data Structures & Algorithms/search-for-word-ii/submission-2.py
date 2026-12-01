class TrieNode:

    def __init__(self):
        self.children = {}
        self.word = None
    
    def addWord(self, word):
        cur = self
        for char in word:
            if char not in cur.children:
                cur.children[char] = TrieNode()
            cur = cur.children[char]
        cur.word = word

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        result = []

        def dfs(r, c, node):
            if node.word:
                result.append(node.word)
                node.word = None

            if (r < 0 or c < 0 or r >= m or c >= n or board[r][c] == '#' or board[r][c] not in node.children):
                return
            
            char = board[r][c]
            child = node.children[char]

            board[r][c] = '#'

            dfs(r + 1, c, child)
            dfs(r - 1, c, child)
            dfs(r, c + 1, child)
            dfs(r, c - 1, child)
            board[r][c] = char

        m, n = len(board), len(board[0])
        root = TrieNode()
        for word in words:
            root.addWord(word)
        
        for i in range(m):
            for j in range(n):
                dfs(i, j, root)

        return result