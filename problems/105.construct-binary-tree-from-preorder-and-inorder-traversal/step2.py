#
# @lc app=leetcode id=105 lang=python3
#
# [105] Construct Binary Tree from Preorder and Inorder Traversal
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        root_val = preorder[0]
        root = TreeNode(preorder[0])
        root_index_at_inorder = inorder.index(root_val)

        has_left = root_index_at_inorder != 0
        if has_left:
            root.left = self.buildTree(
                preorder[1 : root_index_at_inorder + 1],
                inorder[:root_index_at_inorder],
            )

        has_right = root_index_at_inorder != len(inorder) - 1
        if has_right:
            root.right = self.buildTree(
                preorder[root_index_at_inorder + 1 :],
                inorder[root_index_at_inorder + 1 :],
            )

        return root


# @lc code=end
