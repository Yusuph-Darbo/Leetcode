# Approach:
# Split the path by "/" and use a stack to build the canonical path.
# Ignore empty strings and ".", pop for "..", and append valid directory names.
#
# Time: O(n)
# Space: O(n)


class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        paths = path.split("/")

        for cur in paths:
            if cur == "..":
                if stack:
                    stack.pop()

            elif cur != "" and cur != ".":
                stack.append(cur)

        return "/" + "/".join(stack)
