#
# @lc app=leetcode id=127 lang=python3
#
# [127] Word Ladder
#
import collections


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        # if endWord not in wordList:
        #     return 0

        word_list_with_begin = wordList[:]
        word_list_with_begin.append(beginWord)

        pattern_to_words = collections.defaultdict(set)
        word_to_patterns = collections.defaultdict(set)
        word_length = len(beginWord)

        for word in word_list_with_begin:
            for i in range(word_length):
                pattern = word[:i] + "*" + word[i + 1 :]
                pattern_to_words[pattern].add(word)
                word_to_patterns[word].add(pattern)

        transformation_word_count = 1
        neighbers = set([beginWord])
        visited_words = set([beginWord])

        while neighbers:
            if endWord in neighbers:
                return transformation_word_count

            next_neighbers = set()
            for word in neighbers:
                for pattern in word_to_patterns[word]:
                    for neighber in pattern_to_words[pattern]:
                        if neighber not in visited_words:
                            visited_words.add(neighber)
                            next_neighbers.add(neighber)

            neighbers = next_neighbers
            transformation_word_count += 1

        return 0


# @lc code=end
