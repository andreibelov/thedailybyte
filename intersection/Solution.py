class Solution(object):
    def intersection(self, nums1, nums2):
        return self._intersection_native(nums1, nums2)
        return self._intersection_opt(nums1, nums2)
        return self._intersection_naive(nums1, nums2)

    @staticmethod
    def _intersection_native(nums1, nums2):
        nums1_set = set(nums1)
        common = set(nums1_set.intersection(nums2))
        return list(common)

    @staticmethod
    def _intersection_opt(nums1, nums2):
        set_nums1 = set(nums1)

        common = []
        for value in nums2:
            if value in set_nums1:
                common.append(value)
                set_nums1.remove(value)

        return common

    @staticmethod
    def _intersection_naive(nums1, nums2):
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
