class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def merge_two_lists(self, l1: ListNode, l2: ListNode) -> ListNode:
    # def merge_two_lists(self, l1, l2):
        """
        Given two sorted linked lists, merge them together
        in ascending order and return a reference to the merged list
        """

        dummy = ListNode()
        curr = dummy
        while (l1 is not None) or (l2 is not None):
            if (l1 is not None) and (l2 is not None):
                if l1.val < l2.val:
                    node = l1
                    l1 = l1.next
                    node.next = None
                    curr.next = node
                    curr = curr.next
                else:
                    node = l2
                    l2 = l2.next
                    node.next = None
                    curr.next = node
                    curr = curr.next
            elif l1 is not None:
                curr.next = l1
                l1 = None
            else:
                curr.next = l2
                l2 = None
        return dummy.next

def main():
    sol = Solution()
    tests: list[tuple[list[int], list[int], list[int]]] = [
        ([1, 2, 3], [4, 5, 6, None], [1, 2, 3, 4, 5, 6, None]),
        ([1, 3, 5], [2, 4, 6, None], [1, 2, 3, 4, 5, 6, None]),
        ([4, 4, 7], [1, 5, 6, None], [1, 4, 4, 5, 6, 7, None]),
    ]
    for test in tests:
        nums1, nums2, expected = test

        l1_head = ListNode()
        curr = l1_head
        for n in (n for n in nums1 if n is not None):
            curr.next = ListNode(n)
            curr = curr.next
        l1: ListNode = l1_head.next

        l2_head = ListNode()
        curr = l2_head
        for n in (n for n in nums2 if n is not None):
            curr.next = ListNode(n)
            curr = curr.next
        l2: ListNode = l2_head.next

        expected = [n for n in expected if n is not None]

        result: ListNode = sol.merge_two_lists(l1, l2)
        result_list = []
        while result is not None:
            node: ListNode = result
            result_list.append(node.val)
            result = result.next

        success = (expected == result_list)
        print("Pass" if success else "Fail")


if __name__ == "__main__":
    main()
