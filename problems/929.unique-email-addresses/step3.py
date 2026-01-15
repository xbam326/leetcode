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
            split_result = email.split("@")

            if len(split_result) != 2:
                raise ValueError('Email must have one "@".')

            local_part, domain_part = split_result

            local_part_before_plus = local_part.partition("+")[0]
            canonicalized_local_part = local_part_before_plus.replace(".", "")

            if not canonicalized_local_part or not domain_part:
                raise ValueError("local part or domain part is empty.")

            if not domain_part.endswith(".com"):
                raise ValueError('Email must end with ".com".')

            unique_emails.add(f"{canonicalized_local_part}@{domain_part}")

        return len(unique_emails)


# @lc code=end
