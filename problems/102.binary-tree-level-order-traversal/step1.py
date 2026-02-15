#
# @lc app=leetcode id=102 lang=python3
#
# [102] Binary Tree Level Order Traversal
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
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        level_order_values = []
        if root is None:
            return level_order_values
        frontier = collections.deque()
        frontier.append(root)

        while True:
            order_values = []
            next_frontier = collections.deque()
            while frontier:
                node = frontier.popleft()
                order_values.append(node.val)
                if node.left:
                    next_frontier.append(node.left)
                if node.right:
                    next_frontier.append(node.right)
            level_order_values.append(order_values)
            if not next_frontier:
                break
            frontier = next_frontier

        return level_order_values


# @lc code=end
