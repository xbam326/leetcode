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
        if root1 is None and root2 is None:
            return

        def merge_node(child1, child2):
            if child1 is None and child2 is None:
                return
            if child1 and child2:
                return TreeNode(child1.val + child2.val)
            elif child1:
                return TreeNode(child1.val)
            elif child2:
                return TreeNode(child2.val)

        merged_root = merge_node(root1, root2)

        frontier_nodes = collections.deque()
        frontier_nodes.append((merged_root, root1, root2))

        while frontier_nodes:
            frontier_node, node1, node2 = frontier_nodes.popleft()
            if node1 is None:
                node1 = TreeNode()
            if node2 is None:
                node2 = TreeNode()

            for side in ("left", "right"):
                child1 = getattr(node1, side)
                child2 = getattr(node2, side)

                merged_child = merge_node(child1, child2)
                if merged_child:
                    setattr(frontier_node, side, merged_child)
                    frontier_nodes.append((merged_child, child1, child2))

        return merged_root


# @lc code=end
