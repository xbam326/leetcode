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
import collections


class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        frontier = collections.deque([(root, 1)])
        while frontier:

            def is_leaf(node: TreeNode) -> bool:
                return node.left is None and node.right is None

            node, depth = frontier.popleft()
            if is_leaf(node):
                return depth

            if node.left is not None:
                frontier.append((node.left, depth + 1))
            if node.right is not None:
                frontier.append((node.right, depth + 1))

        raise AssertionError("unreachable")


# @lc code=end
