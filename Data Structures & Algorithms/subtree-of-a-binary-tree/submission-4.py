# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], sub_root: Optional[TreeNode]) -> bool:
        """
        thoughts:
        we traverse root using BFS until we find the node with value matching subroot.val
        then we compare both nodes and only append subroot's nodes to the queue?
        but this approach may be wrong as the topics ask for DFS and hash
        """
        matching = False
        # nonlocal matching
        def dfs(root):
            nonlocal sub_root
            nonlocal matching
            if root is None:
                return
            if root.val == sub_root.val:
                # now we check if the same
                matching = True
                sameTree(root, sub_root)
            dfs(root.left)
            if matching:
                return
            dfs(root.right)
        
        def sameTree(root1, root2):
            # root1 = root
            # root2 = sub_node
            nonlocal matching

            if root1 is None and root2 is None:
                return
            
            if (root1 is None and root2) or (root1 and root2 is None):
                matching = False
                return

            if root1.val != root2.val:
                matching = False
                return
            
            sameTree(root1.left, root2.left)
            sameTree(root1.right, root2.right)

        # use DFS to get the root
        dfs(root)
        return matching
        