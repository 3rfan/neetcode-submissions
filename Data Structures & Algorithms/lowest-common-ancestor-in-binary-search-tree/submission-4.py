# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# Recursion solution:
# - think of it in scenarios:
#   - both p and q have values lower than current node -> we recurse in left subtree
#   - both p and q have larger values than current node -> we recurse in right subtree
#   - as soon as they do NOT agree anymore, one is in the left, one is in the right, that will be the lca
# Time: O(log n), n = lenght of tree
# Space: O(H) for h call stack space

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        
        return root