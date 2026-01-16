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

        for charactor, count in charactor_counter.items():
            if count == 1:
                return s.find(charactor)

        return -1


# @lc code=end
