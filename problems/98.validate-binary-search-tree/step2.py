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

        def helper(node: TreeNode, more_than: int, less_than: int):
            if node.left is None and node.right is None:
                return more_than < node.val < less_than
            if node.left is None:
                return more_than < node.val < less_than and helper(
                    node.right, node.val, less_than
                )
            if node.right is None:
                return more_than < node.val < less_than and helper(
                    node.left, more_than, node.val
                )

            return (
                more_than < node.val < less_than
                and helper(node.right, node.val, less_than)
                and helper(node.left, more_than, node.val)
            )

        return helper(root, -float("inf"), float("inf"))


# @lc code=end
