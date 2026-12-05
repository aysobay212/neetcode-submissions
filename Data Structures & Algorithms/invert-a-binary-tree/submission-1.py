# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        perform a BFS on the root node and swap?
        """
        if root is None:
            return
        
        q = [root] # queue
        while q:
            current = q.pop(0) # pop first element

            if current.left is not None and current.right is not None:
                q.append(current.left)
                q.append(current.right)
                
                # swap
                temp = current.left
                current.left = current.right
                current.right = temp

            elif current.left is not None and current.right is None:
                q.append(current.left)
                current.right = current.left
                current.left = None
            elif current.right is not None and current.left is None:
                q.append(current.right)
                current.left = current.right
                current.right = None
        return root