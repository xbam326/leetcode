#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#
# @lc code=start
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checked_num_index = {}

        for index, num in enumerate(nums):
            seached_num = target - num
            if seached_num in checked_num_index:
                return [checked_num_index[seached_num], index]
            checked_num_index[num] = index


# @lc code=end
