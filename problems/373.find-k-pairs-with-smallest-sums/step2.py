#
# @lc app=leetcode id=373 lang=python3
#
# [373] Find K Pairs with Smallest Sums
#

# @lc code=start
import heapq


class Solution:
    def kSmallestPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> List[List[int]]:
        candidate = []

        k_small_pairs = []
        added_pair_set = set((0, 0))

        def enqueue_if_valid_and_not_added(num1_index, num2_index):
            if num1_index >= len(nums1) or num2_index >= len(nums2):
                return
            if (num1_index, num2_index) in added_pair_set:
                return
            heapq.heappush(
                candidate,
                [
                    nums1[num1_index] + nums2[num2_index],
                    [num1_index, num2_index],
                ],
            )
            added_pair_set.add((num1_index, num2_index))

        enqueue_if_valid_and_not_added(0, 0)

        while len(k_small_pairs) < k:
            [_, num1_num2_index] = heapq.heappop(candidate)
            [num1_index, num2_index] = num1_num2_index
            k_small_pairs.append([nums1[num1_index], nums2[num2_index]])
            enqueue_if_valid_and_not_added(num1_index + 1, num2_index)
            enqueue_if_valid_and_not_added(num1_index, num2_index + 1)
        return k_small_pairs


# @lc code=end
