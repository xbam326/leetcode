#
# @lc app=leetcode id=98 lang=python3
#
# [98] Validate Binary Search Tree
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return False

        more_than = -float("inf")
        less_than = float("inf")
        level_nodes_with_range = [(root, more_than, less_than)]

        while level_nodes_with_range:
            next_level_nodes_with_range = []
            for node, more_than, less_than in level_nodes_with_range:
                is_valid_bst_node = more_than < node.val < less_than

                if not is_valid_bst_node:
                    return False

                if node.left is not None:
                    next_level_nodes_with_range.append((node.left, more_than, node.val))
                if node.right is not None:
                    next_level_nodes_with_range.append(
                        (node.right, node.val, less_than)
                    )
            level_nodes_with_range = next_level_nodes_with_range

        return True


# @lc code=end
