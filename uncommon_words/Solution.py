class Solution(object):
    def uncommon_words(self, sentence1, sentence2) -> list[str]:
        return self._uncommon_words_counts(sentence1, sentence2)
        return self._uncommon_words_naive(sentence1, sentence2)
        return self._uncommon_words_native(sentence1, sentence2)

    @staticmethod
    def _uncommon_words_counts(sentence1, sentence2) -> list[str]:
        counts = {}
        for w in sentence1.split():
            counts[w] = counts.get(w, 0) + 1

        for w in sentence2.split():
            counts[w] = counts.get(w, 0) + 1

        uncommon = []
        for w, c in counts.items():
            if c == 1:
                uncommon.append(w)
        return uncommon

    @staticmethod
    def _uncommon_words_naive(sentence1, sentence2) -> list[str]:
        s2 = set(sentence2.split())
        uncommon = []

        for w in set(sentence1.split()):
            if w in s2:
                s2.discard(w)
            else:
                uncommon.append(w)
        uncommon.extend(s2)
        return uncommon

    @staticmethod
    def _uncommon_words_native(sentence1, sentence2) -> list[str]:
        """
        Given two strings representing sentences,
        return the words that are not common to both strings
        (i.e. the words that only appear in one of the sentences).
        You may assume that each sentence is a sequence of unique words
        (without punctuation) correctly separated using space characters.
        """
        s1 = set(sentence1.split())
        s2 = set(sentence2.split())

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
        success = (expected == sol.uncommon_words(sentence1, sentence2))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()