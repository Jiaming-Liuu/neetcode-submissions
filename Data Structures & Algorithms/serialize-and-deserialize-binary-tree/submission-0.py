# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        # generate preorder and inorder
        self.result = ''

        def preorder(root):
            if not root:return
            self.result += str(root.val)
            preorder(root.left)
            preorder(root.right)
                
        def inorder(root):
            if not root:return
            inorder(root.left)
            self.result += str(root.val)
            inorder(root.right)
        
        preorder(root)
        inorder(root)
        
        return self.result
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        n = len(data)
        preorder = list(data[:n // 2])
        inorder = list(data[n // 2:])

        print(preorder, inorder)
        
        hashmap = {val:idx for idx, val in enumerate(inorder)}
        self.pre_index = 0

        def dfs(l, r):
            if l > r:
                return None
            
            root_val = preorder[self.pre_index]
            self.pre_index += 1

            root = TreeNode(root_val)
            mid = hashmap[root_val]

            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)

            return root

        return dfs(0, len(preorder) - 1)