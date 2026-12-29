class Solution(object):
    def is_valid(self, s):
        """
        Given a string only containing the following
        characters `(, ), {, }, [, ]`
        return whether the opening and closing characters are in a valid order.
        :param s:
        :return:
        """
        closing = {
            ']': '[',
            ')': '(',
            '}': '{',
        }
        stack = []
        for curr in s:
            if curr in closing:
                is_empty = not bool(stack)
                if is_empty or (stack[-1] != closing[curr]):
                    return False
                stack.pop()
            else:
                stack.append(curr)

        is_empty = not bool(stack)
        return is_empty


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