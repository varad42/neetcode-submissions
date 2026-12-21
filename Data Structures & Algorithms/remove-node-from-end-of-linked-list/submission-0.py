# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        temp = head

        while temp:
            length += 1
            temp = temp.next

        dummy = ListNode(0)
        dummy.next = head
        current = dummy

        for i in range(length - n):
            current = current.next

        current.next = current.next.next

        return dummy.next
        