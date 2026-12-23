class Solution(object):
    def two_sum(self, nums, k):
        """
        Given an array of integers, return whether two numbers sum to a given target, k.
        """
        return self._two_sum_hash_set(nums, k)
        return self._two_sum_nested(nums, k)

    @staticmethod
    def _two_sum_hash_set(nums, k):
        seen = set()
        for n in nums:
            compl = k - n
            if compl in seen:
                return True
            seen.add(n)
        return False

    @staticmethod
    def _two_sum_nested(nums, k):
        sz = len(nums)
        for i in range(sz):
            for j in range(i + 1, sz):
                if nums[i] + nums[j] == k:
                    return True
        return False

def main():
    sol = Solution()
    tests: list[tuple[list[int], int, bool]] = [
        ([1, 3, 8, 2], 10, True),
        ([3, 9, 13, 7], 8, False),
        ([4, 2, 6, 5, 2], 4, True),
    ]
    for test in tests:
        nums, k, expected = test
        success = (expected == sol.two_sum(nums, k))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()