#
# @lc app=leetcode id=206 lang=python3
#
# [206] Reverse Linked List
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        previous = None

        while node:
            # 元々のnextをforwardに保持しておく
            forward = node.next
            # 現在の処理対象のnodeのnextを一つ前の処理ずみのnodeに変更
            node.next = previous
            # 現在処理したnodeを次のloopのために保持
            previous = node
            # 保持していたnextを戻す
            node = forward

        # 最後に処理ずみのnodeがpreviousに入っているのでpreviousを返す
        return previous


# @lc code=end
