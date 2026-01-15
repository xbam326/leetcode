#
# @lc app=leetcode id=929 lang=python3
#
# [929] Unique Email Addresses
#

# @lc code=start
class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        unique_emails = set()

        for email in emails:
            normalized_email = ""
            is_after_plus = False
            email.partition("@")
            for i, c in enumerate(email):
                # ドメインパートのルール
                if c == "@":
                    normalized_email.join(email[i:])
                    break

                # ローカルパートのルール
                if c == "." or is_after_plus:
                    continue
                if c == "+":
                    is_after_plus = True
                    continue

                normalized_email.join(c)

            unique_emails.add(normalized_email)

        return len(unique_emails)


# @lc code=end
