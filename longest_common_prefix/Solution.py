from typing import List

from html5lib.treeadapters.sax import prefix


class Solution(object):
    def longest_common_prefix(self, strs: List[str]):
        """
        Given an array of strings, return the longest common prefix that is shared amongst all strings.
        """
        if len(strs) == 0:
            return ""

        min_len = len(strs[0])
        for s in strs:
            min_len = min(min_len, len(s))

        idx = 0
        curr = None
        arr = list("")
        while idx < min_len:
            for s in strs:
                if curr is None:
                    curr = s[idx]
                if curr != s[idx]:
                    return "".join(arr)
            if curr is not None: arr.append(curr)
            curr = None
            idx += 1
        return "".join(arr)


def main():
    sol = Solution()
    for test in [
        (["colorado", "color", "cold"], "col"),
        (["a", "b", "c"], ""),
        ([], ""),
        (["spot", "spotty", "spotted"], "spot"),
    ]:
        res = sol.longest_common_prefix(test[0])
        expected = test[1]
        # print('result: "{}"; expected: "{}"'.format(res, expected))
        print("Pass" if expected == res else "Fail")


if __name__ == "__main__":
    main()
