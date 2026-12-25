class Solution(object):
    def uncommon_words(self, sentence1, sentence2) -> list[str]:
        """
        Given two strings representing sentences,
        return the words that are not common to both strings
        (i.e. the words that only appear in one of the sentences).
        You may assume that each sentence is a sequence of unique words
        (without punctuation) correctly separated using space characters.
        """
        s1 = set(sentence1.split(" "))
        s2 = set(sentence2.split(" "))

        uncommon = list(s1.symmetric_difference(s2))
        return uncommon


def main():
    sol = Solution()
    tests: list[tuple[str, str, list[str]]] = [
        ("the quick", "brown fox", ["the", "quick", "brown", "fox"]),
        ("the tortoise beat the haire", "the tortoise lost to the haire", ["beat", "to", "lost"]),
        ("copper coffee pot", "hot coffee pot", ["copper", "hot"]),
    ]
    for test in tests:
        sentence1, sentence2, expected = test
        print("{}".format(sol.uncommon_words(sentence1, sentence2)))
        success = (expected == sol.uncommon_words(sentence1, sentence2))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()