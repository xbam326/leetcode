#
# @lc app=leetcode id=387 lang=python3
#
# [387] First Unique Character in a String
#

# @lc code=start


class Solution:
    def firstUniqChar(self, s: str) -> int:
        charactor_to_index = dict()
        seen_charactors = set()

        for index, charactor in enumerate(s):
            if charactor in charactor_to_index:
                del charactor_to_index[charactor]
                continue

            if charactor in seen_charactors:
                continue

            charactor_to_index[charactor] = index
            seen_charactors.add(charactor)

        if charactor_to_index:
            return next(iter(charactor_to_index.values()))

        return -1


# @lc code=end
