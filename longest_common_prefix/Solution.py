from typing import List


class Solution(object):
    def longest_common_prefix(self, strs: List[str]):
        """
        Given an array of strings, return the longest common prefix that is shared amongst all strings.
        """
        return self._longest_common_prefix_zip(strs)
        return self._longest_common_prefix_all(strs)
        return self._longest_common_prefix_for_else(strs)
        return self._longest_common_prefix_native(strs)

    def _longest_common_prefix_zip(self, strs: list[str]) -> str:
        """
        # zip(*strs) pairs characters column-by-column and automatically stops at the shortest string
        # the argument-unpacking operator (``*``) passes each string in ``strs`` to ``zip()``
        # as a separate positional argument
        #
        # Note: Because zip(*strs) stops at the shortest word, an empty input list []
        # or an empty string [""] safely returns "" without needing an upfront guard
        """

        prefix = []
        for chars in zip(*strs):
            if len(set(chars)) > 1:
                break
            prefix.append(chars[0])
        return "".join(prefix)

    def _longest_common_prefix_all(self, strs: list[str]) -> str:
        if len(strs) == 0:
            return ""

        min_len = len(strs[0])
        for s in strs:
            min_len = min(min_len, len(s))

        arr = []
        for idx in range(min_len):
            char = strs[0][idx]
            if not all(s[idx] == char for s in strs):
                break
            arr.append(char)

        return "".join(arr)

    def _longest_common_prefix_for_else(self, strs: list[str]) -> str:
        if len(strs) == 0:
            return ""

        min_len = len(strs[0])
        for s in strs:
            min_len = min(min_len, len(s))

        prefix = []
        for idx in range(min_len):
            char = strs[0][idx]
            for s in strs:
                if s[idx] != char:
                    break
            else:
                prefix.append(char)
                continue  # Inner loop succeeded; move to next idx
            break  # Inner loop broke; exit outer loop too

        return "".join(prefix)

    def _longest_common_prefix_native(self, strs: list[str]) -> str:

        if len(strs) == 0:
            return ""

        min_len = len(strs[0])
        for s in strs:
            min_len = min(min_len, len(s))

        arr = []
        for idx in range(min_len):
            curr = strs[0][idx]
            for s in strs:
                if curr != s[idx]:
                    return "".join(arr)
            arr.append(curr)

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
