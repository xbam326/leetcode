#
# @lc app=leetcode id=103 lang=python3
#
# [103] Binary Tree Zigzag Level Order Traversal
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
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        zigzag_level_order_values = []
        if root is None:
            return zigzag_level_order_values

        current_level = [root]
        is_odd_level = False

        while current_level:
            current_values = collections.deque()
            next_level = []
            for current in current_level:
                if is_odd_level:
                    current_values.appendleft(current.val)
                else:
                    current_values.append(current.val)
                if current.left:
                    next_level.append(current.left)
                if current.right:
                    next_level.append(current.right)

            zigzag_level_order_values.append(list(current_values))
            current_level = next_level
            is_odd_level = not is_odd_level

        return zigzag_level_order_values


# @lc code=end
