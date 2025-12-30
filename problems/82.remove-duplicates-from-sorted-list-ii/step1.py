#
# @lc app=leetcode id=82 lang=python3
#
# [82] Remove Duplicates from Sorted List II
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        targetNode = head
        lastVal = -float("inf")
        distinctNumNodeHead = None
        distinctNumNodeTail = None

        while targetNode:
            if targetNode.val != lastVal:
                if targetNode.next is None or targetNode.val != targetNode.next.val:
                    # headが見つかっていない場合はheadに保持しておく
                    if distinctNumNodeHead is None:
                        distinctNumNodeHead = targetNode
                        distinctNumNodeTail = targetNode
                    else:
                        distinctNumNodeTail.next = targetNode
                        distinctNumNodeTail = distinctNumNodeTail.next
            lastVal = targetNode.val
            targetNode = targetNode.next

        if distinctNumNodeTail:
            distinctNumNodeTail.next = None

        return distinctNumNodeHead


# @lc code=end
