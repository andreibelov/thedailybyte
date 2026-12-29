class Solution(object):
    BR_PAIRS = {
        '[': ']',
        '(': ')',
        '{': '}',
    }
    def is_valid(self, s):
        """
        Given a string only containing the following
        characters `(, ), {, }, [, ]`
        return whether the opening and closing characters are in a valid order.
        :param s:
        :return:
        """
        stack = []
        for curr in s:
            if curr in self.BR_PAIRS:
                stack.append(self.BR_PAIRS[curr])
            else:
                if (not stack) or (stack[-1] != curr):
                    return False
                stack.pop()
        return not stack


def main():
    sol = Solution()
    tests: list[tuple[str, bool]] = [
        ("(){}[]", True),
        ("(({[]}))", True),
        ("{(})", False),
    ]
    for test in tests:
        s, expected = test
        success = expected == sol.is_valid(s)
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
