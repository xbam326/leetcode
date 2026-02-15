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
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        level_order_values = []
        if root is None:
            return level_order_values

        current_level = [root]
        while current_level:
            current_values = []
            next_level = []
            for current in current_level:
                current_values.append(current.val)
                if current.left:
                    next_level.append(current.left)
                if current.right:
                    next_level.append(current.right)

            level_order_values.append(current_values)
            current_level = next_level

        return level_order_values


# @lc code=end
