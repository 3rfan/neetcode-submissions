# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# Goal: return a list of nodes, that are only visible from RIGHT side of the tree
# "right" is defined as the rightmost layer of the tree
#
# Questions:
# - Input validation needed? -> no
# - empty node input is possible -> yes
# - values of nodes unique? -> no
# - NOT a bst
#
# Initial plan:
# - the target nodes are always the last nodes in each level
# - perform bfs, add last node to result list
# - Time: O(H)
# - Space: O(H), H = height of tree

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # empty node check:
        if not root:
            return []

        result = []
        queue = deque([])
        queue.append(root)

        while queue:
            n = len(queue)

            for i in range(n):
                currNode = queue.popleft()

                if (i == n - 1):
                    result.append(currNode.val)

                if (currNode.left):
                    queue.append(currNode.left)

                if (currNode.right):
                    queue.append(currNode.right)


        return result