# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# plan:
# - perform inorder traversal, if node.val < previous value, return false
# - return true otherwise

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        previousValue = float("-inf")

        def helper(node: TreeNode | None) -> bool:
            nonlocal previousValue

            if not node:
                return True

            # asses left subtree
            if not helper(node.left):
                return False

            # assess current node, it should be strictly greater than last seen highest values, otherwise its false
            if node.val <= previousValue:
                return False
            # we update previousValue to keep track of last seen value
            previousValue = node.val

            # assess right subtree
            return helper(node.right)


        return helper(root)