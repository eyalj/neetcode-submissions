# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return self.dfs(root, 1)
    
    def dfs(self,root:Optianl[TreeNode],level) -> int:
        if root.left is None and root.right is None:
            return level
        left = 0
        right = 0
        if root.left is not None:
            left = self.dfs(root.left, level+1)
        if root.right is not None:
            right = self.dfs(root.right, level+1)
        return max(left,right)
        