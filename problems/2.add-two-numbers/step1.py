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
        hasCarry = False

        while l1 or l2 or hasCarry:
            # 繰り上げのみ
            if l1 is None and l2 is None:
                total = 1
            elif l1 is None:
                total = l2.val + 1 if hasCarry else l2.val
            elif l2 is None:
                total = l1.val + 1 if hasCarry else l1.val
            else:
                total = l1.val + l2.val + 1 if hasCarry else l1.val + l2.val

            if total > 9:
                hasCarry = True
                total -= 10
            else:
                hasCarry = False

            fixed_node.next = ListNode(total)
            fixed_node = fixed_node.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next


# @lc code=end
