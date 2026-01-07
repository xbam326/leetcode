#
# @lc app=leetcode id=347 lang=python3
#
# [347] Top K Frequent Elements
#

from collections import defaultdict


# @lc code=start
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_frequency = defaultdict(int)
        for num in nums:
            num_to_frequency[num] += 1

        num_frequency_order = sorted(
            num_to_frequency, key=num_to_frequency.get, reverse=True
        )

        return num_frequency_order[:k]


# @lc code=end
