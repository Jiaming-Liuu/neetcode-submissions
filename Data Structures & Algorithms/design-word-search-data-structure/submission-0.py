class Node:

    def __init__(self):
        self.children = {}
        self.is_word = False

class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        cur = self.root
        for char in word:
            if char not in cur.children:
                cur.children[char] = Node()
            cur = cur.children[char]
        cur.is_word = True

    def search(self, word: str, cur=None) -> bool:
        if not cur:
            cur = self.root
        for i in range(len(word)):
            if word[i] == '.':
                for key in cur.children.keys():
                    if self.search(key + word[i + 1:], cur):
                        return True
                return False
            elif word[i] not in cur.children:
                return False
            else:
                cur = cur.children[word[i]]
        return cur.is_word
