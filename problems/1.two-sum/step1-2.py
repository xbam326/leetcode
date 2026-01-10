#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#
import bisect


# @lc code=start
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_nums = list(enumerate(nums))
        sorted_index_nums = sorted(index_nums, key=lambda item: item[1])

        for index, (root_index, num) in enumerate(sorted_index_nums):
            search_num = target - num
            candidate_index = (
                bisect.bisect_left(
                    sorted_index_nums[index + 1 :], search_num, key=lambda x: x[1]
                )
                + index
                + 1
            )
            if candidate_index >= len(sorted_index_nums):
                continue
            if sorted_index_nums[candidate_index][1] == search_num:
                return (
                    min([root_index, sorted_index_nums[candidate_index][0]]),
                    max([root_index, sorted_index_nums[candidate_index][0]]),
                )


# @lc code=end
