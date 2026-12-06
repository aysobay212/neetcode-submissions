# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        q = [root]
        res = [[root.val]]
        while q:
            qs = len(q)
            vals = []
            res.append(vals)
            for _ in range(qs):
                curr = q.pop(0)
                if curr.left:
                    q.append(curr.left)
                    vals.append(curr.left.val)
                
                if curr.right:
                    q.append(curr.right)
                    vals.append(curr.right.val) 
        return res[:-1]