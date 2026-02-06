#
# @lc app=leetcode id=617 lang=python3
#
# [617] Merge Two Binary Trees
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def mergeTrees(
        self, root1: Optional[TreeNode], root2: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        if root1 is None and root2 is None:
            return None

        if root1 is None:
            root1, root2 = root2, root1

        # root1 is not None
        merged = TreeNode(root1.val)
        if root2 is not None:
            merged.val += root2.val
            merged.left = self.mergeTrees(root1.left, root2.left)
            merged.right = self.mergeTrees(root1.right, root2.right)
        else:
            merged.left = self.mergeTrees(root1.left, None)
            merged.right = self.mergeTrees(root1.right, None)

        return merged


# @lc code=end
