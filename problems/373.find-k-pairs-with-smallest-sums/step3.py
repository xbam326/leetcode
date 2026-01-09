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
        added_indice = set()

        smallest_pairs = []

        def enqueue_if_valid_and_not_added(i, j):
            if i >= len(nums1) or j >= len(nums2):
                return
            if (i, j) in added_indice:
                return
            heapq.heappush(candidate, [nums1[i] + nums2[j], [i, j]])
            added_indice.add((i, j))

        enqueue_if_valid_and_not_added(0, 0)

        while len(smallest_pairs) < k:
            _sum, [n1_index, n2_index] = heapq.heappop(candidate)
            smallest_pairs.append([nums1[n1_index], nums2[n2_index]])
            enqueue_if_valid_and_not_added(n1_index + 1, n2_index)
            enqueue_if_valid_and_not_added(n1_index, n2_index + 1)

        return smallest_pairs


# @lc code=end
