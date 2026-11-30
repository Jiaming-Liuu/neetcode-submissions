# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Build hashmap
        hashmap = {val:idx for idx, val in enumerate(inorder)}
        self.pre_index = 0

        def dfs(l, r):
            # l, r are boundaries for left and right subtree in inorder traversal list
            if l > r:
                return None
            
            root_val = preorder[self.pre_index]
            root = TreeNode(root_val)
            mid = hashmap[root_val]
            self.pre_index += 1

            root.left = dfs(l, mid - 1)  # l to mid - 1 are on left subtree
            root.right = dfs(mid + 1, r) # mid + 1 to r are on right subtree, mid is the root

            return root
        
        return dfs(0, len(preorder) - 1)