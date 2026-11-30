# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head.next or not head.next.next:
            return
        # stage 1, find midpoint
        slow, fast = head, head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        # stage 2, reverse second half
        second = slow.next
        slow.next = None
        prev, curr = None, second
        while curr:
            temp = curr.next
            prev, curr.next = curr, prev
            curr = temp
        start = prev
        # stage 3, rebuild the list
        c = head
        while start:
            t1, t2 = c.next, start.next
            c.next, start.next = start, t1
            c, start = t1, t2
            # rebuild the list
        return 