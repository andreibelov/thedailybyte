class ListNode:
    def __init__(self, val=0, next=None):
        self.val: int = val
        self.next: ListNode | None = next


class Solution(object):
    def find_middle_node(self, head: ListNode) -> ListNode:
        # def find_middle_node(self, head):
        """
        Given a non-empty linked list, return the middle node of the list.
        If the linked list contains an even number of elements,
        return the node closer to the end.
        """
        fast: ListNode | None = head
        slow: ListNode | None = head

        while (fast is not None) and (fast.next is not None):
            slow = slow.next
            fast = fast.next.next

        return slow


def main():
    sol = Solution()
    tests: list[tuple[list[int], int]] = [
        ([1, 2, 3, None], 2),
        ([1, 2, 3, 4, None], 3),
        ([1, None], 1),
    ]

    for test in tests:
        nums, expected = test

        dummy = ListNode()
        tail = dummy
        for nbr in (nbr for nbr in nums if nbr is not None):
            tail.next = ListNode(nbr)
            tail = tail.next
        head: ListNode = dummy.next

        result: ListNode | None = sol.find_middle_node(head)
        success = (expected == result.val)
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
