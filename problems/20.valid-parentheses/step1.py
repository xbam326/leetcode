#
# @lc app=leetcode id=20 lang=python3
#
# [20] Valid Parentheses
#

# @lc code=start
class Solution:
    def isValid(self, s: str) -> bool:
        parentheses_stack = []
        open_parentheses = {"(", "{", "["}
        close_parentheses = {")", "}", "]"}

        # @staticmethod
        # def _is_valid_open_parentheses_order(parentheses_stack, input_open_parentheses):
        #     if not parentheses_stack:
        #         return input_open_parentheses == "("
        #     elif parentheses_stack[-1] == "(":
        #         return input_open_parentheses == "{"
        #     elif parentheses_stack[-1] == "{":
        #         return input_open_parentheses == "["
        #     else:
        #         return False

        @staticmethod
        def _is_valid_close_parentheses_order(
            parentheses_stack, input_close_parentheses
        ):
            if not parentheses_stack:
                return False
            elif parentheses_stack[-1] == "(":
                return input_close_parentheses == ")"
            elif parentheses_stack[-1] == "{":
                return input_close_parentheses == "}"
            else:
                return input_close_parentheses == "]"

        for letter in s:
            if letter in open_parentheses:
                # if not _is_valid_open_parentheses_order(parentheses_stack, letter):
                #     return False
                parentheses_stack.append(letter)

            elif letter in close_parentheses:
                if not _is_valid_close_parentheses_order(parentheses_stack, letter):
                    return False
                parentheses_stack.pop()
            else:
                raise ValueError

        return not parentheses_stack


# @lc code=end
