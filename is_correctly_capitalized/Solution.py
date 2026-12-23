class Solution(object):
    def is_correctly_capitalized(self, word: str):
        """
        Given a string, return whether it uses capitalisation correctly.
        A string correctly uses capitalisation if all letters are capitalised,
         no letters are capitalised, or only the first letter is capitalised.
        """
        return word == word.upper() or word == word.lower() or word == word.capitalize()


def main():
    sol = Solution()
    for test in [
        ("USA", True),
        ("Calvin", True),
        ("compUter", False),
        ("coding", True),
    ]:
        print("Pass" if test[1] == sol.is_correctly_capitalized(test[0]) else "Fail")

if __name__ == "__main__":
    main()