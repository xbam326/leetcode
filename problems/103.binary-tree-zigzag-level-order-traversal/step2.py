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
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        zigzag_level_order_values = []
        if root is None:
            return zigzag_level_order_values

        current_level_nodes = [root]
        level = 0

        while current_level_nodes:
            current_level_values = []
            next_level_nodes = []
            for current in current_level_nodes:
                current_level_values.append(current.val)
                if current.left:
                    next_level_nodes.append(current.left)
                if current.right:
                    next_level_nodes.append(current.right)

            if level % 2:
                current_level_values.reverse()
            zigzag_level_order_values.append(current_level_values)
            current_level_nodes = next_level_nodes
            level += 1

        return zigzag_level_order_values


# @lc code=end
