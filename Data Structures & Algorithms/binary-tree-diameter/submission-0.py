# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        sol=0
        def height(node):
            nonlocal sol
            if(node is None):
                return 0
            left=height(node.left)
            right=height(node.right)
            sol=max(sol, left+right)
            return 1+max(left,right)
        height(root)
        return sol
        
        