#
# @lc app=leetcode id=49 lang=python3
#
# [49] Group Anagrams
#

# @lc code=start
import collections


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_to_word = collections.defaultdict(list)
        for word in strs:
            sorted_word = "".join(sorted(word))
            sorted_to_word[sorted_word].append(word)

        return [sorted_to_word.values()]


# @lc code=end
