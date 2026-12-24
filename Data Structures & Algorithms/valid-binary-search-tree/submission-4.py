# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Goal: return true if a given tree is a bst, return false otherwise
#
# Questions/information:
# - is input validation needed? -> no, always at least 1 node in tree
#
# Initial plan:
# - perform dfs, if at any level the bst constraint is broken, return false
# - else return true
# - Time: O(n), n = number of nodes in tree
# - Space: O(h), h = number of recursive stack calls

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def helper(node: TreeNode | None, low: int, high: int) -> bool:
            if not node:
                return True
            if node.val <= low or node.val >= high:
                return False
            leftValid = helper(node.left, low, node.val)
            rightValid = helper(node.right, node.val, high)

            return leftValid and rightValid

        return helper(root, float("-inf"), float("inf"))