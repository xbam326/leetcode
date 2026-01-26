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
        word_length = len(beginWord)

        for word in word_list_with_begin:
            for i in range(word_length):
                pattern = word[:i] + "*" + word[i + 1 :]
                pattern_to_words[pattern].add(word)

        transformation_word_count = 1
        neighbers = set([beginWord])
        visited_words = set([beginWord])

        while neighbers:
            if endWord in neighbers:
                return transformation_word_count

            next_neighbers = set()
            for word in neighbers:
                for i in range(word_length):
                    pattern = word[:i] + "*" + word[i + 1 :]
                    for next_word in pattern_to_words[pattern]:
                        if next_word not in visited_words:
                            visited_words.add(next_word)
                            next_neighbers.add(next_word)

            neighbers = next_neighbers
            transformation_word_count += 1

        return 0


# @lc code=end
