# Approach:
# Use a stack to build the resulting string. If the current character
# is adjacent alphabetically (including a/z wraparound) to the top,
# remove the top character; otherwise, push the current character.
#
# Time: O(n)
# Space: O(n)


class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for c in s:
            if stack:
                diff = abs(ord(stack[-1]) - ord(c))

                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            stack.append(c)

        return "".join(stack)
