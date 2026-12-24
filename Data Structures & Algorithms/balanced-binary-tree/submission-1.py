# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# Goal: return true if binary tree is balanced, false otherwise 
# "balanced" -> if abs diff between heights of left and right subtrees, is not more than 1
#
# Initial plan:
# - global balanced variable, set to true
# - perform a dfs, if at any level, the balanced constraint does not hold, set balanced to false, return
# - return balanced
# - Time: O(n), n = amount of nodes in the tree
# - Space: O(h), h = amount of recursive stack calls (balanced O(log n), skewed O(n))

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True

        def helper(node: TreeNode | None) -> int:
            nonlocal balanced

            if not node:
                return 0

            # get left and right heigh
            leftHeight = helper(node.left)
            rightHeight = helper(node.right)

            # compare abs difference, if larger than 1, set balanced to false, return
            if abs(leftHeight - rightHeight) > 1:
                balanced = False

            # return height + 1
            return max(leftHeight, rightHeight) + 1

        helper(root)

        return balanced