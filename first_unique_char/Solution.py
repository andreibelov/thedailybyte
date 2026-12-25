class Solution(object):
    def first_unique_char(self, s):
        """
        Given a string, return the index of its first unique character.
         If a unique character does not exist, return -1.
        """
        return self._first_unique_char_freq(s)
        return self._first_unique_char_stored_idx(s)

    @staticmethod
    def _first_unique_char_freq(s):
        counts = {}
        for letter in s:
            counts[letter] = counts.get(letter, 0) + 1

        for i, letter in enumerate(s):
            if counts[letter] == 1:
                return i
        return -1

    @staticmethod
    def _first_unique_char_stored_idx(s):
        positions = {}

        for index, character in enumerate(s):
            if character in positions:
                positions[character] = None
            else:
                positions[character] = index

        val = -1
        for index in positions.values():
            if index is not None:
                val = index
                break

        return val


def first_uniq_char(s):
    positions = {}

    for index, character in enumerate(s):
        if character in positions:
            positions[character] = None
        else:
            positions[character] = index

    return min(
        (index for index in positions.values() if index is not None),
        default=-1,
    )


def main():
    sol = Solution()
    tests: list[tuple[str, int]] = [
        ("abcabd", 2),
        ("thedailybyte", 1),
        ("developer", 0),
    ]
    for test in tests:
        s, expected = test
        success = (expected == sol.first_unique_char(s))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
