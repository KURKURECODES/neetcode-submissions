# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if(root is None):
            return 0
        maximum=root.val
        def mps(root: Optional[TreeNode]):
            if(root is None):
             return 0
            nonlocal maximum
            leftval=mps(root.left)
            rightval=mps(root.right)
            cpm=root.val+max(leftval,rightval,0)
            tsil=root.val+max(leftval,0)+max(rightval,0)
            maximum=max(cpm,maximum,tsil)
            return cpm
        mps(root)
        return maximum



        
        