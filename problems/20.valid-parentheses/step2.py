#
# @lc app=leetcode id=20 lang=python3
#
# [20] Valid Parentheses
#

# @lc code=start
class Solution:
    def isValid(self, s: str) -> bool:
        open_parentheses = {"(", "{", "["}
        close_parentheses = {")", "}", "]"}
        open_parentheses_stack = []

        open_to_close = {
            "(": ")",
            "{": "}",
            "[": "]",
        }

        for char in s:
            if char in open_parentheses:
                open_parentheses_stack.append(char)
            elif char in close_parentheses:
                if not open_parentheses_stack:
                    return False
                if open_to_close[open_parentheses_stack[-1]] != char:
                    return False
                open_parentheses_stack.pop()
            else:
                raise ValueError("Invalid input: only parentheses are allowed")

        return not open_parentheses_stack


# @lc code=end
