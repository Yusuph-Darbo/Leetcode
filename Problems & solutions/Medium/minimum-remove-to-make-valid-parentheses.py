# Approach:
# Use a stack to remove unmatched closing parentheses during the first pass.
# Then remove any unmatched opening parentheses while building the result.
#
# Time: O(n)
# Space: O(n)


class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        left_count = 0
        right_count = 0
        stack = []
        res = []

        for c in s:
            if c == "(":
                left_count += 1
            elif c == ")":
                right_count += 1

            if right_count > left_count:
                right_count -= 1
            else:
                stack.append(c)

        while stack:
            char = stack.pop()

            if left_count > right_count and char == "(":
                left_count -= 1
            else:
                res.append(char)

        return res[::-1]
