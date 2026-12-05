# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # diameter = longest path in root.left + longest path in root.right
        # note that the longest path does not need to pass through the root that is passed
        diameter = 0

        def dfs(node):
            nonlocal diameter # let dfs modify the variable in diameterOfBinaryTree

            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            diameter = max(diameter, left + right)

            return 1 + max(left, right)

        dfs(root)
        return diameter