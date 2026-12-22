# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

# Goal: return a list of lists, where each sublist is a level of the bst (with nodes on same level)
#
# Information/Questions:
# - empty tree possible? -> yes
# - None tree possible? -> no
# - amount of nodes in the tree? -> 3000
#
# Initial plan:
# - bfs
# - instead of doing basic bfs, we check the length of the queue at each iteration, then we perform standard add left, add right n times for n = length of queue at that particular level
# - safeguard against empty tree
# - Time: O(V + E) = O(H)
# - Space: O(H), H = height of the tree

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        queue = deque([])
        queue.append(root)

        result = []

        while queue:
            n = len(queue)
            # maybe create array with n positions for optimized space
            level_list = [0] * n

            for i in range(n):
                currNode = queue.popleft()
                level_list[i] = currNode.val

                if currNode.left:
                    queue.append(currNode.left)

                if currNode.right:
                    queue.append(currNode.right)

            result.append(level_list)

        return result
