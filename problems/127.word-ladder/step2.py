#
# @lc app=leetcode id=127 lang=python3
#
# [127] Word Ladder
#

# @lc code=start
import collections


class NeighberWord:
    def __init__(self):
        self.pattern_to_neighbers = collections.defaultdict(set)

    def add_word(self, word):
        for pattern in self.word_to_pattern_iter(word):
            self.pattern_to_neighbers[pattern].add(word)

    @staticmethod
    def word_to_pattern_iter(word):
        for i in range(len(word)):
            yield word[:i], word[i + 1 :]

    def get_neighber_iter(self, word):
        for pattern in self.word_to_pattern_iter(word):
            for neighber in self.pattern_to_neighbers[pattern]:
                yield neighber


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        neighber_words = NeighberWord()
        neighber_words.add_word(beginWord)
        for word in wordList:
            neighber_words.add_word(word)

        visited_words = {beginWord}
        neighbers = {beginWord}
        transformation_word_count = 1

        while neighbers:
            if endWord in neighbers:
                return transformation_word_count

            next_neighbers = set()
            for neighber in neighbers:
                for next_neighber in neighber_words.get_neighber_iter(neighber):
                    if next_neighber in visited_words:
                        continue
                    visited_words.add(next_neighber)
                    next_neighbers.add(next_neighber)
            neighbers = next_neighbers
            transformation_word_count += 1

        return 0


# @lc code=end
