from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # tree empty
        if not root:
            return root

        # if there are nodes, recursively change them, dfs

        # initialize queue, deque for efficient O(1) removals from front
        queue = deque([root])

        while queue:
            currNode = queue.popleft()
            temp_tree = currNode.left
            currNode.left = currNode.right
            currNode.right = temp_tree
            if currNode.left:
                queue.append(currNode.left)
            if currNode.right:
                queue.append(currNode.right)

        return root
        