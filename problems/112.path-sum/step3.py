#
# @lc app=leetcode id=112 lang=python3
#
# [112] Path Sum
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections


class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root is None:
            return False
        total_val = root.val

        frontier = collections.deque()
        frontier.append((root, total_val))

        while frontier:
            frontier_node, val = frontier.popleft()

            is_leaf = frontier_node.left is None and frontier_node.right is None

            if is_leaf and val == targetSum:
                return True

            if frontier_node.left:
                frontier.append((frontier_node.left, val + frontier_node.left.val))

            if frontier_node.right:
                frontier.append((frontier_node.right, val + frontier_node.right.val))

        return False


# @lc code=end
