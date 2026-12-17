# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # if both trees empty they are equal
        if (not p) and (not q):
            return True

        # if one is empty while the other is not, they are NOT equal
        if (not p and q) or (not q and p):
            return False

        # if their values differ, they are NOT equal
        if (p.val != q.val):
            return False

        # else we keep recursing on the children, both left children and right children, so for both we compare their left child and their right child
        return (self.isSameTree(p.left, q.left)) and (self.isSameTree(p.right, q.right))