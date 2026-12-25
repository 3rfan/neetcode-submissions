# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# goal: return true if subTree is indeed a subtree of our maintree
#
# initial plan:
# - subroot is empty -> true
# - root is empty -> false
# - check if subroot is same tree as our current tree
# - check if subroot is contained in our left subtree
# - check if subroot is contained in our right subtree
# - Time: O(n * m), n,m are amount of nodes in both given trees
# - Space: O(h), h = amount of recursive stack calls = height of the tree

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True

        if not root:
            return False

        def isSameTree(p: TreeNode | None, q: TreeNode | None) -> bool:
            if not p and not q:
                return True

            if (p and not q) or (not p and q):
                return False

            if p.val != q.val:
                return False

            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

        return isSameTree(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
            