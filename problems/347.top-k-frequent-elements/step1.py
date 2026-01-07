#
# @lc app=leetcode id=347 lang=python3
#
# [347] Top K Frequent Elements
#
from collections import Counter


# @lc code=start
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)

        frequent_nums = []

        for num, _count in counter.most_common():
            frequent_nums.append(num)
            if len(frequent_nums) == k:
                break

        return frequent_nums


# @lc code=end
