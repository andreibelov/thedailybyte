class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):

    def remove_nth_from_end(self, head, n):
        return self._remove_nth_from_end_two_ptrs(head, n)
        return self._remove_nth_from_end_idx(head, n)

    @staticmethod
    def _remove_nth_from_end_two_ptrs(head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode()
        dummy.next = head

        fast = dummy
        slow = dummy

        while n > 0:
            fast = fast.next
            n -= 1

        while fast.next is not None:
            fast = fast.next
            slow = slow.next

        target = slow.next
        slow.next = target.next
        target.next = None

        return dummy.next

    @staticmethod
    def _remove_nth_from_end_idx(head: ListNode | None, n: int) -> ListNode | None:
        if (n <= 0) or (head is None):
            return head

        nodes: list[ListNode] = []

        curr = head
        while curr is not None:
            nodes.append(curr)
            curr = curr.next

        sz = len(nodes)

        if n > sz:
            return head

        target_idx = sz - n

        if target_idx == 0:
            head = nodes[target_idx].next
        else:
            nodes[target_idx - 1].next = nodes[target_idx].next
        return head


def main():
    sol = Solution()
    tests: list[tuple[list[int], int, list[int]]] = [
        ([1, 2, 3, None], 1, [1, 2, None]),
        ([1, 2, 3, None], 2, [1, 3, None]),
        ([1, 2, 3, None], 3, [2, 3, None]),
        ([1, None], 1, [None]),
        ([1, 2, None], 1, [1, None]),
        ([1, 2, None], 2, [2, None]),
        ([1, 2, 3, 4, 5, None], 1, [1, 2, 3, 4, None]),
        ([1, 2, 3, 4, 5, None], 2, [1, 2, 3, 5, None]),
        ([1, 2, 3, 4, 5, None], 3, [1, 2, 4, 5, None]),
        ([1, 2, 3, 4, 5, None], 4, [1, 3, 4, 5, None]),
        ([1, 2, 3, 4, 5, None], 5, [2, 3, 4, 5, None]),
        ([1, 1, 1, None], 1, [1, 1, None]),
        ([1, 1, 1, None], 2, [1, 1, None]),
        ([1, 1, 1, None], 3, [1, 1, None]),
        ([-1, -2, -3, None], 2, [-1, -3, None]),
        ([-1, 0, 1, None], 2, [-1, 1, None]),
        ([0, 0, 0, None], 2, [0, 0, None]),
        ([-9223372036854775808, 0, 9223372036854775807, None], 2, [-9223372036854775808, 9223372036854775807, None]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, None], 1, [1, 2, 3, 4, 5, 6, 7, 8, 9, None]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, None], 5, [1, 2, 3, 4, 5, 7, 8, 9, 10, None]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, None], 10, [2, 3, 4, 5, 6, 7, 8, 9, 10, None]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, None], 5, [1, 2, 3, 4, 6, 7, 8, 9, None]),
        ([5, 5, 5, 5, 5, None], 3, [5, 5, 5, 5, None]),
        ([1, 2, 1, 2, 1, None], 2, [1, 2, 1, 1, None]),
        ([10, 20, 30, 40, 50, None], 2, [10, 20, 30, 50, None]),
        ([50, 40, 30, 20, 10, None], 3, [50, 40, 20, 10, None]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, None], 51, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, None]),
        ([1, 2, 3, 1, 2, 3, None], 2, [1, 2, 3, 1, 3, None]),
        ([5, 5, 5, 8, 5, 5, None], 3, [5, 5, 5, 5, 5, None]),
        ([1, 1, 2, 3, 5, 8, 13, None], 3, [1, 1, 2, 3, 8, 13, None]),
        ([1, 2, 3, 4, 5, 6, 7, 8, None], 8, [2, 3, 4, 5, 6, 7, 8, None]),
        ([2, 4, 6, 8, 10, None], 3, [2, 4, 8, 10, None]),
        ([1, 3, 5, 7, 9, None], 2, [1, 3, 5, 9, None]),
        ([2, 3, 5, 7, 11, 13, None], 3, [2, 3, 5, 11, 13, None]),
        ([1, 2, 4, 8, 16, 32, None], 3, [1, 2, 4, 16, 32, None]),
        ([1, 10, 100, 1000, 10000, None], 3, [1, 10, 1000, 10000, None]),
        ([5, 4, 3, 2, 1, None], 3, [5, 4, 2, 1, None]),
        ([65, 66, 67, 68, 69, None], 3, [65, 66, 68, 69, None]),
        ([1, 1000, 1000000, 1000000000, None], 2, [1, 1000, 1000000000, None]),
        ([5, 10, 15, 20, 25, None], 5, [10, 15, 20, 25, None]),
        ([1, 5, 10, 50, 100, 500, 1000, None], 3, [1, 5, 10, 50, 500, 1000, None]),
        ([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31, None], 2, [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 31, None]),
        ([10, 20, 30, 99, 40, 50, None], 3, [10, 20, 30, 40, 50, None]),
        ([-3, -2, -1, 0, 1, 2, 3, None], 3, [-3, -2, -1, 0, 2, 3, None]),
        ([1, 2, 2, 3, 3, 3, 4, 4, 4, 4, None], 5, [1, 2, 2, 3, 3, 4, 4, 4, 4, None]),
    ]

    for test in tests:
        nums1, n, expected = test

        dummy = ListNode()
        tail = dummy
        for nbr in (nbr for nbr in nums1 if nbr is not None):
            tail.next = ListNode(nbr)
            tail = tail.next
        head: ListNode = dummy.next

        expected = [nbr for nbr in expected if nbr is not None]

        result: ListNode = sol.remove_nth_from_end(head, n)
        result_list = []
        while result is not None:
            node: ListNode = result
            result_list.append(node.val)
            result = result.next

        success = (expected == result_list)
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
