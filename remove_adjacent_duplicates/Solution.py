class Solution(object):
    def remove_adjacent_duplicates(self, s):
        """
        Given a string s containing only lowercase letters,
        continuously remove adjacent characters that are the same and return the result.
        """
        stack = []
        for curr in s:
            if stack and stack[-1] == curr:
                stack.pop()
            else:
                stack.append(curr)
        return "".join(stack)


def main():
    sol = Solution()
    tests: list[tuple[str, str]] = [
        ("abccba", ""),
        ("abbaca", "ca"),
        ("foobar", "fbar"),
        ("abccbefggfe", "a"),
    ]
    for test in tests:
        s, expected = test
        success = expected == sol.remove_adjacent_duplicates(s)
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
