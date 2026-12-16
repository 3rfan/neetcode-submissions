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
# Time: O(n)
# Space: O(h)

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Shared scoreboard tracking the longest path found across any node
        max_diameter = 0

# Bottom-up DFS: updates max_diameter as a side effect, returns downward height (in edges)
        def heightFinder(tree: TreeNode | None) -> int:
            # Allow reassigning max_diameter in the outer scope instead of creating a local variable (doing '=' in python assumes assigning local variable)
            nonlocal max_diameter

            # Base case: empty node contributes 0 edges downward
            if not tree:
                return 0

            # Measure longest downward edge-path on left and right subtrees first
            left_height = heightFinder(tree.left)
            right_height = heightFinder(tree.right)

            # Longest path bending through this node uses BOTH branches; update global best
            currDiameter = left_height + right_height
            if currDiameter > max_diameter:
                max_diameter = currDiameter

            # Report upward to parent: path can only continue down ONE branch (+1 edge to parent)
            return 1 + max(left_height, right_height)

        # Trigger DFS from root to populate max_diameter (ignore returned tree height)
        heightFinder(root)

        return max_diameter
        
        