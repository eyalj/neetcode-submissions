# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        return self.isValidBst(root,(float("-inf"),float("inf")))
        
    def isValidBst(self,root,v_range) -> bool:
        if (not root.left and not root.right) and (root.val > v_range[0] and root.val <v_range[1]):
            return True
        if not (root.val > v_range[0] and root.val < v_range[1]):
            return False
        leftValid = True
        RightValid = True
        if root.left :
            leftValid = self.isValidBst(root.left,(v_range[0],root.val))
        if root.right:
            RightValid = self.isValidBst(root.right,(root.val,v_range[1]))

        return leftValid and RightValid