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
        node_stack = []
        node = head
        reversed_head = None

        while node:
            node_stack.append(node)
            node = node.next

        while node_stack:
            node = node_stack.pop()
            if node_stack:
                node.next = node_stack[-1]
            else:
                node.next = None

            if reversed_head is None:
                reversed_head = node

        return reversed_head


# @lc code=end
