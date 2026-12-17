# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# How to design recursive tree solutions:
# 1. Define the question for a single node (or pair of nodes), assuming the recursive
#    calls already solve the smaller left and right subtrees.
# 2. Pick traversal direction:
#    - Pre-order (top-down): check current node FIRST, then recurse (good for matching/early exit).
#    - Post-order (bottom-up): recurse on left/right FIRST, then combine results (good for height/balance/diameter).
# 3. Handle base cases first (usually `if not node:` — and for two trees, both None vs. one None).
# 4. Return type match: if the helper returns the same type as the main method, no inner helper
#    or `nonlocal` tracker is needed.
# 5. Edge case note: recursion uses O(H) call stack space; on a deeply skewed tree (H = N),
#    mention switching to iterative DFS (explicit stack) or BFS (queue) to avoid RecursionError.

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