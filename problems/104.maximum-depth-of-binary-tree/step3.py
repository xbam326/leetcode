#
# @lc app=leetcode id=104 lang=python3
#
# [104] Maximum Depth of Binary Tree
#

# @lc code=start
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

        to_visit = [(root, 1)]
        max_depth = 0

        while to_visit:
            node, depth = to_visit.pop()
            max_depth = max(depth, max_depth)
            if node.left is not None:
                to_visit.append((node.left, depth + 1))
            if node.right is not None:
                to_visit.append((node.right, depth + 1))

        return max_depth


# @lc code=end
