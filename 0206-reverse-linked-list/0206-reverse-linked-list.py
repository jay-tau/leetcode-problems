# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev: ListNode | None = None
        curr: ListNode | None = head

        if head is None:
            return head

        while curr:
            temp: ListNode | None = curr.next
            curr.next = prev

            prev = curr
            curr = temp

        return prev
