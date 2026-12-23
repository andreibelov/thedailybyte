from sympy import false


class Solution(object):
    def valid_palindrome(self, s: str):
        def is_palindrome(start: int, end: int) -> bool:
            while start < end:
                if s[start] != s[end]:
                    return False
                start += 1
                end -= 1
            return True

        left = 0
        right = len(s) - 1
        while left < right:
            if s[left] != s[right]:
                skip_left = is_palindrome(left + 1, right)
                skip_right = is_palindrome(left, right - 1)
                return skip_left or skip_right
            left += 1
            right -= 1

        return True


def main():
    sol = Solution()
    tests: list[tuple[str, bool]] = [
        ("a", True),
        ("aa", True),
        ("ab", True),
        ("abcba", True),
        ("foobof", True),
        ("abccab", False),
        ("amadam", True),
        ("madama", True),
        ("cupuupucu", True),
        ("cupuufxoohdfpgjdmysgvhmvffcnqxjjxqncffvmhvgsymdjgpfdhooxfuupuc", True),
    ]
    for test in tests:
        success: bool = test[1] == sol.valid_palindrome(test[0])
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
