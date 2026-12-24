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
        result = True
        
        def helper(node: TreeNode | None) -> None:
            nonlocal result

            if not node:
                return

            if node.left and node.left.val >= node.val:
                result = False
                return
            elif node.right and node.right.val <= node.val:
                result = False
                return
            
            helper(node.left)
            helper(node.right)

        helper(root)

        return result