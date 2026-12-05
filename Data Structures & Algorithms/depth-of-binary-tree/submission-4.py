# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # BFS can be modified to store depth
        if root is None:
            return 0 # no depth
        
        depth = 0
        q = [root] # queue

        while q:
            q_len = len(q)
            # observe that the number of nodes in the queue is the number of nodes in such a layer
            # that needs to be processed, and thus this is able to track depth
            for _ in range(q_len):
                current = q.pop(0)

                if current.left is not None:
                    q.append(current.left)
                if current.right is not None:
                    q.append(current.right)

            depth += 1
        return depth