# Approach:
# Greedily place a bucket to the right of each hamster when possible.
# Otherwise, use an empty spot to its left. Skip covered positions to
# avoid placing duplicate buckets. Return -1 if a hamster cannot be fed.
#
# Time: O(n)
# Space: O(1)


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i = 0
        res = 0

        while i < n:
            if hamsters[i] == "H":
                if i + 1 < n and hamsters[i + 1] == ".":
                    res += 1
                    i += 2

                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    res += 1
                else:
                    return -1

            i += 1

        return res
