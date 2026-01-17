#
# @lc app=leetcode id=560 lang=python3
#
# [560] Subarray Sum Equals K
#
import itertools
import collections


# @lc code=start
class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        accumlate_nums = list(itertools.accumulate(nums, initial=0))
        remain_accumlate_counter = collections.Counter(accumlate_nums)
        total_patterns = 0
        for start in range(len(accumlate_nums) - 1):
            accumlate_num = accumlate_nums[start]
            remain_accumlate_counter[accumlate_num] -= 1
            total_patterns += remain_accumlate_counter[accumlate_num + k]

        return total_patterns


# @lc code=end
