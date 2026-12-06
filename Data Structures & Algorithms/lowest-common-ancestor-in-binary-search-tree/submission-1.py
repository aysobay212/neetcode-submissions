# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # case 1: nodes are on the opposite subtree relative to the root
        # compare p and q with root
        # if the values are on opposite subtrees of the root node, then the root itself is the LCA
        if (p.val < root.val and q.val > root.val) or (p.val > root.val and q.val < root.val):
            return root
        
        # case 2: left subtree
        elif (p.val < root.val and q.val < root.val):
            return self.lowestCommonAncestor(root.left, p, q)
        # case 3: right subtree
        elif (p.val > root.val and q.val > root.val):
            return self.lowestCommonAncestor(root.right, p, q)
        
        # case 4: the root itself
        else:
            return root
        
