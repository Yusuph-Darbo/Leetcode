# Approach:
# Use 1D DP where dp[i] stores the LCS length ending at text1[i].
# Track the best previous subsequence length while iterating through text2.
# Update dp[i] whenever the characters match.
#
# Time: O(m * n)
# Space: O(n)


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [0] * len(text1)
        longest = 0

        for c in text2:
            cur_length = 0
            for i, val in enumerate(dp):

                if cur_length < val:
                    cur_length = val

                elif c == text1[i]:
                    dp[i] = cur_length + 1
                    longest = max(longest, cur_length + 1)

        return longest
