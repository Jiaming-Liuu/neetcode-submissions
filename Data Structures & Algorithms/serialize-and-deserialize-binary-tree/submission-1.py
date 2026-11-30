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
        preorder, inorder = [], []

        def dfs_pre(root):
            if not root:return
            preorder.append(str(root.val))
            dfs_pre(root.left)
            dfs_pre(root.right)
                
        def dfs_in(root):
            if not root:return
            dfs_in(root.left)
            inorder.append(str(root.val))
            dfs_in(root.right)
        
        dfs_pre(root)
        dfs_in(root)
        
        return ','.join(preorder) + '#' + ','.join(inorder)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        preorder, inorder = data.split('#')

        if not preorder:
            return None
        
        preorder = preorder.split(',')
        inorder = inorder.split(',')
        
        hashmap = {val:idx for idx, val in enumerate(inorder)}
        self.pre_index = 0

        def dfs(l, r):
            if l > r:
                return None
            
            root_val = preorder[self.pre_index]
            self.pre_index += 1

            root = TreeNode(int(root_val))
            mid = hashmap[root_val]

            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)

            return root

        return dfs(0, len(inorder) - 1)