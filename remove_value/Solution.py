class ListNode:
    def __init__(self, val=0, next=None):
        self.val: int = val
        self.next: ListNode | None = next

class Solution(object):
    def remove_value(self, head:  ListNode | None, value: int) ->  ListNode | None:
        # def remove_value(self, head, value):
        """
        Given a linked list and a value, remove all nodes containing
        the provided value, and return the resulting list.
        """
        dummy = ListNode()
        dummy.next = head

        curr = dummy
        while curr.next is not None:
            if curr.next.val == value:
                node = curr.next
                curr.next = curr.next.next
                node.next = None
            else:
                curr = curr.next
        return dummy.next

def main():
    sol = Solution()
    tests: list[tuple[list[int], int, list[int]]] = [
        ([1, 2, 3, None], 3, [1, 2, None]),
        ([8, 1, 1, 4, 12, None], 1, [8, 4, 12, None]),
        ([7, 12, 2, 9, None], 7, [12, 2, 9, None]),
    ]

    for test in tests:
        nums1, value, expected = test

        dummy = ListNode()
        tail = dummy
        for nbr in (nbr for nbr in nums1 if nbr is not None):
            tail.next = ListNode(nbr)
            tail = tail.next
        head: ListNode = dummy.next

        expected = [nbr for nbr in expected if nbr is not None]

        result: ListNode = sol.remove_value(head, value)
        result_list = []
        while result is not None:
            node: ListNode = result
            result_list.append(node.val)
            result = result.next

        success = (expected == result_list)
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()