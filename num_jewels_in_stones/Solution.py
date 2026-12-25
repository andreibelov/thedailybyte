class Solution(object):
    def num_jewels_in_stones(self, jewels, stones):
        jewels_set = set(jewels)
        count = 0
        for st in stones:
            if st in jewels_set:
                count += 1
        return count

def main():
    sol = Solution()
    tests: list[tuple[str, str, int]] = [
        ("abc", "ac", 2),
        ("Af", "AaaddfFf", 3),
        ("AYOPD", "ayopd", 0),
    ]
    for test in tests:
        jewels, stones, expected = test
        success = (expected == sol.num_jewels_in_stones(jewels, stones))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()