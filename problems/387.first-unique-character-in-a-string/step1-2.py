#
# @lc app=leetcode id=387 lang=python3
#
# [387] First Unique Character in a String
#

# @lc code=start
import collections


class Solution:
    def firstUniqChar(self, s: str) -> int:
        charactor_counter = collections.Counter(s)
        for i, c in enumerate(s):
            if charactor_counter[c] == 1:
                return i

        return -1


# @lc code=end
