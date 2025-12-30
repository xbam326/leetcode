#
# @lc app=leetcode id=2 lang=python3
#
# [2] Add Two Numbers
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        fixed_node = dummy

        n1, n2 = l1, l2
        carry = 0

        while n1 or n2 or carry:
            v1 = n1.val if n1 else 0
            v2 = n2.val if n2 else 0

            total = v1 + v2 + carry
            carry, fixed_node_val = divmod(total, 10)
            fixed_node.next = ListNode(fixed_node_val)
            fixed_node = fixed_node.next

            if n1:
                n1 = n1.next
            if n2:
                n2 = n2.next

        return dummy.next


# @lc code=end
