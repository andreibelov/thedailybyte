class Solution(object):
    def intersection(self, nums1, nums2):
        """
        Given two integer arrays, return their intersection.
        Note: the intersection is the set of elements that are common to both arrays.
        """

        nums1_set = set(nums1)
        nums2_set = set(nums2)

        common = set()
        for n in nums2_set:
            if n in nums1_set:
                common.add(n)
        return list(common)


def main():
    sol = Solution()
    tests: list[tuple[list[int], list[int], list[int]]] = [
        ([2, 4, 4, 2], [2, 4], [2, 4]),
        ([1, 2, 3, 3], [3, 3], [3]),
        ([2, 4, 6, 8], [1, 3, 5, 7], []),
    ]
    for test in tests:
        nums1, nums2, expected = test
        success = (expected == sol.intersection(nums1, nums2))
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
