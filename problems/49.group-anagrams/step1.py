#
# @lc app=leetcode id=49 lang=python3
#
# [49] Group Anagrams
#

# @lc code=start
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_to_str = {}
        for str in strs:
            sorted_str = "".join(sorted(str))
            if sorted_str in sorted_to_str:
                sorted_to_str[sorted_str].append(str)
            else:
                sorted_to_str[sorted_str] = [str]

        return [value for value in sorted_to_str.values()]


# @lc code=end
