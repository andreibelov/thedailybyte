class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def reverse_list(self, head):
        curr = head
        prev = None
        while curr is not None:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev

def main():
    sol = Solution()
    tests: list[tuple[list[int]]] = [
        ([1, 2, 3],),
        ([7, 15, 9, 2],),
        ([1],),
        ([],),
    ]

    for test in tests:
        (nums, ) = test

        nodes = [ListNode(i) for i in nums]
        last_idx = len(nodes) - 1
        for i in range(last_idx):
            nodes[i].next = nodes[i + 1]

        head: ListNode | None = nodes[0] if last_idx > -1 else None

        result: ListNode = sol.reverse_list(head)

        curr = result
        success = True
        expected = [el.val for el in nodes[::-1]]
        for i in range(len(expected)):
            if expected[i] != curr.val:
                success = False
                break
            curr = curr.next

        success = curr is None if success else success

        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
