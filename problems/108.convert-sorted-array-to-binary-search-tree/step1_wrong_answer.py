#
# @lc app=leetcode id=108 lang=python3
#
# [108] Convert Sorted Array to Binary Search Tree
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        binary_root = None

        def add_binary_node(binary_node, num):
            if num < binary_node.val:
                if binary_node.left is None:
                    binary_node.left = TreeNode(num)
                else:
                    return add_binary_node(binary_node.left, num)
            else:
                if binary_node.right is None:
                    binary_node.right = TreeNode(num)
                else:
                    return add_binary_node(binary_node.right, num)

        for num in nums:
            if binary_root is None:
                binary_root = TreeNode(num)
                continue
            add_binary_node(binary_root, num)

        return binary_root


# @lc code=end
