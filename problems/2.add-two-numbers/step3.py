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
        carry = 0

        n1, n2 = l1, l2

        while n1 or n2 or carry:
            val1 = n1.val if n1 else 0
            val2 = n2.val if n2 else 0

            total = val1 + val2 + carry
            carry, fixed_node_val = divmod(total, 10)

            fixed_node.next = ListNode(fixed_node_val)
            fixed_node = fixed_node.next

            if n1:
                n1 = n1.next
            if n2:
                n2 = n2.next

        return dummy.next


# @lc code=end
