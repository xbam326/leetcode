#
# @lc app=leetcode id=703 lang=python3
#
# [703] Kth Largest Element in a Stream
#

# @lc code=start
import heapq


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heapifyed_values = nums
        heapq.heapify(self.heapifyed_values)

    def add(self, val: int) -> int:
        heapq.heappush(self.heapifyed_values, val)

        return heapq.nlargest(self.k, self.heapifyed_values)[-1]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
# @lc code=end
