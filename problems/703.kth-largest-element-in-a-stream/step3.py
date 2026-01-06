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
        self.top_k_values = []

        for n in nums:
            self.add(n)

    def add(self, val: int) -> int:
        heapq.heappush(self.top_k_values, val)
        self._trim_to_top_k()

        return self.top_k_values[0]

    def _trim_to_top_k(self):
        while len(self.top_k_values) > self.k:
            heapq.heappop(self.top_k_values)


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
# @lc code=end
