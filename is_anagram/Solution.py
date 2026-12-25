class Solution(object):
    def is_anagram(self, s, t):
        """
        This question is asked by Facebook.
        Given two strings s and t return whether s is an anagram of t.
        """
        if len(s) != len(t):
            return False
        counts = {}

        for letter in s:
            counts[letter] = counts.get(letter, 0) + 1

        for letter in t:
            if letter not in counts:
                return False

            counts[letter] -= 1

            if counts[letter] < 0:
                return False

        return True


def main():
    sol = Solution()
    tests: list[tuple[str, str, bool]] = [
        ("cat", "tac", True),
        ("listen", "silent", True),
        ("program", "function", False),
        ("ab", "abc", False),
        ("aabb", "aaab", False),
    ]
    for test in tests:
        s, t, expected = test
        success = (expected == sol.is_anagram(s, t))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()