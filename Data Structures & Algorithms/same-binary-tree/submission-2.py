# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# goal: return true if 2 given trees are equivalent, false otherwise
#
# "equivalent" if: 
# - trees have exact same shape
# - trees have exact same values at exact same nodes
#
# Questions:
# - input validation needed? -> yes
#
# Initial plan:
# - both trees empty -> true
# - if values of p and q is not equal, we return false
# - Time: O(n), n = amount of nodes in the tree
# - Space: O(h), h = amount of recursive stack calls (balanced: O(log n), skewed: O(n))

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        
        if (not p and q) or (p and not q):
            return False

        if p.val != q.val:
            return False

        if not self.isSameTree(p.left, q.left):
            return False

        if not self.isSameTree(p.right, q.right):
            return False

        return True
        