# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#
# diameter = longest continuous path counted in edges (NOT nodes) between any two nodes anywhere in the tree
# sometimes root is not included in diameter
#
# diameter of a tree -> longest downward edge-path on left + longest downward edge-path on right for EVERY node
# the diameter itself, is the max of these

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # initializing the variable to return
        max_diameter = 0

        # dfs approach, need helper function
        def heightFinder(tree: TreeNode | None) -> int:
            nonlocal max_diameter
            
            if not tree:
                return 0

            left_height = heightFinder(tree.left)
            right_height = heightFinder(tree.right)

            currDiameter = left_height + right_height

            if currDiameter > max_diameter:
                max_diameter = currDiameter
            
            return 1 + max(left_height, right_height)

        heightFinder(root)

        return max_diameter
        
        