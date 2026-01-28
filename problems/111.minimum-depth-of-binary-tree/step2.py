#
# @lc app=leetcode id=111 lang=python3
#
# [111] Minimum Depth of Binary Tree
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        def min_depth_helper(root: TreeNode) -> int:
            if root.left is None and root.right is None:
                return 1
            if root.left is None:
                return min_depth_helper(root.right) + 1
            if root.right is None:
                return min_depth_helper(root.left) + 1

            return min(min_depth_helper(root.left), min_depth_helper(root.right)) + 1

        return min_depth_helper(root)


# @lc code=end
