#
# @lc app=leetcode id=703 lang=python3
#
# [703] Kth Largest Element in a Stream
#


# @lc code=start
from bisect import insort


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.sorted_nums = sorted(nums)[-k:]

    def add(self, val: int) -> int:
        insort(self.sorted_nums, val)
        if len(self.sorted_nums) > self.k:
            self.sorted_nums.pop(0)
        return self.sorted_nums[0]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)# @lc code=end
