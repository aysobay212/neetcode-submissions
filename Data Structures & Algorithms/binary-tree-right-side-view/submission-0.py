# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # BFS and print right most?

        if root is None:
            return []
        res = []
        q = [root]
        while q:
            res.append(q[-1].val)
            qs = len(q)
            for _ in range(qs):
                curr = q.pop(0)

                if curr.left:
                    q.append(curr.left)
                
                if curr.right:
                    q.append(curr.right)
            
            
        return res