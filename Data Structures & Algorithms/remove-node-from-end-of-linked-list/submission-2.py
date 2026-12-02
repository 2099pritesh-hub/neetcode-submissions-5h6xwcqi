# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        cur = head
        while cur:
            length += 1
            cur = cur.next
        
        i = length - n
        if i == 0: return head.next

        cur = head
        j = 0
        while cur:
            if j + 1 == i:
                cur.next = cur.next.next
                return head
            cur = cur.next
            j += 1