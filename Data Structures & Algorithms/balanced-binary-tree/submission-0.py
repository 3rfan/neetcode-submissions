# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Initial plan:
# - check length of left and right on each node
# - if diff beetween left height and right height > 1, we set the tracked value to false 
# - else it means we checked all the nodes and their heights were not differing by more than 1, so return unchanged balance (= True)

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        balanced = True

        def heightFinder(root: TreeNode | None) -> int:
            nonlocal balanced

            if not root:
                return 0

            # get length of left and right and compare their abs subtraction
            left_height = heightFinder(root.left)
            right_height = heightFinder(root.right)


            if (abs(left_height - right_height) > 1):
                balanced = False

            return 1 + max(left_height, right_height)

        heightFinder(root)

        return balanced