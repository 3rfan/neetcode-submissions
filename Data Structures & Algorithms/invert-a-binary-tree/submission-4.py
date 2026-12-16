# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # base case
        if not root:
            return root

        # dfs pre-order, we change the subtrees at this level
        temp_tree = root.right
        root.right = root.left
        root.left = temp_tree

        # recursive call on left tree and right tree
        self.invertTree(root.left)
        self.invertTree(root.right)

        # return updated root
        return root