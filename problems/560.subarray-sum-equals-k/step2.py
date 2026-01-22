#
# @lc app=leetcode id=560 lang=python3
#
# [560] Subarray Sum Equals K
#

# @lc code=start
import collections


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total_count = 0
        prefix_sum = 0
        prefix_sum_to_count = collections.defaultdict(int, {0: 1})

        for num in nums:
            prefix_sum += num
            total_count += prefix_sum_to_count[prefix_sum - k]
            prefix_sum_to_count[prefix_sum] += 1
        return total_count


# @lc code=end
