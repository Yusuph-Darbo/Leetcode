# Approach:
# Use two pointers to greedily match characters of t in s.
# A character matches if it is equal to the current character in s
# or can be obtained by incrementing it (with z wrapping to a).
#
# Time: O(n + m)
# Space: O(1)


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i = 0
        j = 0
        n = len(s)

        for c in t:
            if c == s[i]:
                i += 1

            i = max(i, j + 1)

            if c == s[j]:
                j += 1

            if i == n:
                return True

        return False
