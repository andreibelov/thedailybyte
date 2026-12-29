class Solution(object):
    def backspace_compare(self, S, T):
        """
        Given two strings s and t, which represents a sequence of keystrokes,
        where # denotes a backspace, return whether the sequences produce the same result.
        """
        def process(payload):
            stack = []
            for curr in payload:
                if curr != '#':
                    stack.append(curr)
                elif stack:
                    stack.pop()
            return "".join(stack)

        res_one = process(S)
        res_two = process(T)
        return res_one == res_two


def main():
    sol = Solution()
    tests: list[tuple[str, str, bool]] = [
        ("ABC#", "CD##AB", True),
        ("como#pur#ter", "computer", True),
        ("cof#dim#ng", "code", False),
    ]
    for test in tests:
        s, t, expected = test
        success = (expected == sol.backspace_compare(s, t))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
