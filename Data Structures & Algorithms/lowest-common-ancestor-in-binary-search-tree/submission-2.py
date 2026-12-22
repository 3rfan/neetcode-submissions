# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# Goal: return lowest common ancestor betwen two given nodes
#
# Info/Questions: 
# - a node can be its own ancestor
# - input validation needed? -> no
# - BST: every left subtree smaller than node, every right subtree larger than node
#
# Initial plan:
# - initialise a "result" node that is initially set to None
# - traverse left and right subtrees through dfs and return current node if it has p and q as its direct descendants
# - since we perform a bottom up approach, the first instance that we find (where left and right subtrees are p and q), that is the lca, we can just return it
# - Time: O(H) height of the tree
# - Space: O(H) (callstack space)
#
# Optimized plan:
# - Since it is a bst with only unique values, we can do it without recursion.
# - the following scenarios can come up:
# - both p and q have lower value than curr node:
#   - we have to continue in the left subtree
# - both p and q have LARGER value than curr node:
#   - we have to continue in the RIGHT subtree
# - if they are different, then it means they are each in a separate subtree, in this case currNode will be the LCA
# - Time: O(H)
# - Space: O(1) only counter, no recursive stack calls

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        pointer = root

        while pointer:
            if p.val > pointer.val and q.val > pointer.val:
                pointer = pointer.right
            elif p.val < pointer.val and q.val < pointer.val:
                pointer = pointer.left
            else:
                return pointer
        
        return pointer

        