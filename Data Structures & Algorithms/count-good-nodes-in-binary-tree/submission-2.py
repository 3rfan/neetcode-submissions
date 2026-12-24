# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# Goal: return amount of "good" nodes in a binary tree
# "good" is classified as a node X, for which: there is no node Y with a higher value than it, from the root to it (node X)
# 
# Questions:
# - input validation needed? -> no, always at least 1 node in input tree
#
# Initial plan:
# - perform dfs with a helper variable keeping track of amount of good nodes
# - 
# - dfs while passing max_value as a parameter on each call, if we reach end (None), return
# - if current node value is larger or equal to currMax, update both helper variable and currMax, recurse left subtree and recurse right subtree
# - 
# - return helper variable
# - Time: O(n), n = amount of nodes in the tree
# - Space: O(h), for h recursive stack calls

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        goodAmount = 0

        def helper(node: treeNode | None, currMax: int) -> None:
            nonlocal goodAmount

            if not node:
                return

            if node.val >= currMax:
                goodAmount += 1
                currMax = node.val

            helper(node.left, currMax)
            helper(node.right, currMax)

        helper(root, root.val)

        return goodAmount
        