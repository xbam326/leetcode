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
        sum_heap = [[nums1[0] + nums2[0], [0, 0]]]

        k_small_pairs = []
        processed_pair_set = set((0, 0))

        while len(k_small_pairs) < k:
            [_, num1_num2_index] = heapq.heappop(sum_heap)
            [num1_index, num2_index] = num1_num2_index
            k_small_pairs.append([nums1[num1_index], nums2[num2_index]])
            if (
                num1_index + 1 < len(nums1)
                and (num1_index + 1, num2_index) not in processed_pair_set
            ):
                heapq.heappush(
                    sum_heap,
                    [
                        nums1[num1_index + 1] + nums2[num2_index],
                        [num1_index + 1, num2_index],
                    ],
                )
                processed_pair_set.add((num1_index + 1, num2_index))
            if (
                num2_index + 1 < len(nums2)
                and (num1_index, num2_index + 1) not in processed_pair_set
            ):
                heapq.heappush(
                    sum_heap,
                    [
                        nums1[num1_index] + nums2[num2_index + 1],
                        [num1_index, num2_index + 1],
                    ],
                )
                processed_pair_set.add((num1_index, num2_index + 1))
        return k_small_pairs


# @lc code=end
