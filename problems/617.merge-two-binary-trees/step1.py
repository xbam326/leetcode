#
# @lc app=leetcode id=617 lang=python3
#
# [617] Merge Two Binary Trees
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
    def mergeTrees(
        self, root1: Optional[TreeNode], root2: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        if root1 is None:
            return root2
        if root2 is None:
            return root1

        merged_root = TreeNode(root1.val + root2.val)

        frontier_nodes = collections.deque()
        frontier_nodes.append((merged_root, root1, root2))

        def merge_node(child1, child2):
            if child1 is None and child2 is None:
                return
            if child1 and child2:
                return TreeNode(child1.val + child2.val)
            elif child1:
                return TreeNode(child1.val)
            elif child2:
                return TreeNode(child2.val)

        while frontier_nodes:
            frontier_node, node1, node2 = frontier_nodes.popleft()
            if node1 is None:
                node1 = TreeNode()
            if node2 is None:
                node2 = TreeNode()
            left_merged_node = merge_node(node1.left, node2.left)
            if left_merged_node:
                frontier_node.left = left_merged_node
                frontier_nodes.append((left_merged_node, node1.left, node2.left))
            right_merged_node = merge_node(node1.right, node2.right)
            if right_merged_node:
                frontier_node.right = right_merged_node
                frontier_nodes.append((right_merged_node, node1.right, node2.right))

        return merged_root


# @lc code=end
