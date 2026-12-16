# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # apply dfs (recursion)

        # base case
        if not root:
            return 0

        # recursive calls
        # we need to have the MAX depth, therefore we take the MAX of the left and right subtrees
        # and add 1 for current node
        return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1 

        