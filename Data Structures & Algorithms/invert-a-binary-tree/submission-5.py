# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# Initial plan:
# - recurse through dfs
# - at each level, swap the left and right subtree
# - hold reference to root
# - Time: O(n), n = amount of nodes in the tree
# - Space: O(h), h = amount of recursive stackframe calls

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # empty tree case
        if not root:
            return root
        
        tempNode = root.right
        root.right = root.left
        root.left = tempNode

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
        
        