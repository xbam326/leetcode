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
        depth = 1

        to_visit = [root]

        while to_visit:
            next_to_visit = []
            for node in to_visit:
                if node.left is None and node.right is None:
                    return depth
                if node.left is not None:
                    next_to_visit.append(node.left)
                if node.right is not None:
                    next_to_visit.append(node.right)

            to_visit = next_to_visit
            depth += 1


# @lc code=end
