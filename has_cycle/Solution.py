class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def has_cycle(self, head):
        fast: ListNode = head
        slow: ListNode = head

        while (fast is not None) and (fast.next is not None):
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                # pos, start = self.find_cycle_start(head, slow)
                # self.print_cycle(head, pos, start)
                return True

        # self.print_list(head)
        return False

    @staticmethod
    def find_cycle_start(head, start: ListNode) -> tuple[int, ListNode]:
        pos = 0
        curr = head
        while curr != start:
            pos += 1
            curr = curr.next
            start = start.next
        return pos, start

    @staticmethod
    def print_list(head):
        curr: ListNode | None = head
        print("([", end='')
        if curr is not None:
            print("{}".format(curr.val), end='')
        while (curr is not None) and (curr.next is not None):
            curr = curr.next
            print(", {}".format(curr.val), end='')
        print("], {}, {}),".format(-1, 'False'))

    @staticmethod
    def print_cycle(head: ListNode, pos: int, slow: ListNode):
        print("([", end='')
        curr = head
        while curr is not slow:
            print("{}, ".format(curr.val), end='')
            curr = curr.next

        while curr.next is not slow:
            print("{}, ".format(curr.val), end='')
            curr = curr.next
        print("{}".format(curr.val), end='')
        print("], ", end='')
        print("{}, {}),".format(pos, 'True'))


def main():
    sol = Solution()
    tests: list[tuple[list[int], int, bool]] = [
        ([1, 2, 3], 0, True),
        ([1, 2, 3], -1, False),
        ([1], 0, True),
        ([], -1, False),
        ([1], -1, False),
        ([1, 2], 0, True),
        ([1, 2], 1, True),
        ([1, 2], -1, False),
        ([1, 2, 3, 4, 5], 0, True),
        ([1, 2, 3, 4, 5], 2, True),
        ([1, 2, 3, 4, 5], 3, True),
        ([1], 0, True),
        ([1, 2, 3], 2, True),
        ([1, 2, 3, 4, 5], 4, True),
        ([1, 2, 2, 3, 3, 3], -1, False),
        ([1, 2, 2, 3, 3, 3], 2, True),
        ([-3, -2, -1, 0, 1, 2, 3], -1, False),
        ([-3, -2, -1, 0, 1, 2, 3], 3, True),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99], -1, False),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99], 0, True),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99], 50, True),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99], 98, True),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1, True),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 8, True),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, True),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 5, True),
        ([-9223372036854775808, -1, 0, 1, 9223372036854775807], -1, False),
        ([-9223372036854775808, -1, 0, 1, 9223372036854775807], 2, True),
        ([42, 42, 42, 42, 42], -1, False),
        ([42, 42, 42, 42, 42], 2, True),
    ]

    for test in tests:
        nums, pos, expected = test

        nodes = [ListNode(i) for i in nums]
        last_idx = len(nodes) - 1
        for i in range(last_idx):
            nodes[i].next = nodes[i + 1]
        if pos != -1:
            nodes[last_idx].next = nodes[pos]

        head: ListNode | None = nodes[0] if last_idx > -1 else None

        result: bool = sol.has_cycle(head)
        success = (expected == result)
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
