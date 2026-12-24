# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# Initial plan:
# - keep a global variable as the max_diameter
# - perform bfs:
#   - at each node, we get check if the sum of left and right subtree is larger than max_diameter, if so update
# - at end, return max_diameter
# - Time: O(n), n = number of nodes in tree
# - Space: O(h), h = amount of recursive stack calls, (balanced O(log n), skewed O(n))

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0

        def helper(node: TreeNode | None) -> int:
            nonlocal max_diameter

            if not node:
                return 0

            # get length of left subtree
            leftHeight = helper(node.left)
            # get length of right subtree
            rightHeight = helper(node.right)
            # check if longer than max_helper, update if needed
            currDiameter = leftHeight + rightHeight

            if currDiameter > max_diameter:
                max_diameter = currDiameter

            # return 1 + ...
            return max(leftHeight, rightHeight) + 1

        helper(root)

        return max_diameter