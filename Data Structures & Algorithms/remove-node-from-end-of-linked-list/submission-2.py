# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        tempo = head
        while tempo:
            tempo = tempo.next
            size += 1

        dummy = ListNode(0, head)
        tempo = dummy
        for _ in range(size - n):
            tempo = tempo.next

        tempo.next = tempo.next.next
        return dummy.next
        