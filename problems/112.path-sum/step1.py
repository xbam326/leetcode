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
        accumulate = root.val
        frontier = collections.deque()
        frontier.append((root, accumulate))

        while frontier:
            frontier_node, accumulate = frontier.popleft()
            if frontier_node.left is None and frontier_node.right is None:
                if accumulate == targetSum:
                    return True
            if frontier_node.left is not None:
                next_accumulate = accumulate + frontier_node.left.val
                frontier.append((frontier_node.left, next_accumulate))

            if frontier_node.right is not None:
                next_accumulate = accumulate + frontier_node.right.val
                frontier.append((frontier_node.right, next_accumulate))

        return False


# @lc code=end
