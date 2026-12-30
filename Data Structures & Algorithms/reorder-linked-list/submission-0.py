# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        length = 0
        curr = head
        while curr:
            length +=1
            curr = curr.next
        left = head
        curr = head

        mid = (length + 1) // 2

        for i in range(mid - 1):
            curr = curr.next

        right = curr.next
        curr.next = None
        left = head

        prev = None
        curr2 = right
        while curr2:
            nxt = curr2.next
            curr2.next = prev
            prev = curr2
            curr2 = nxt

        right = prev
        curr1 = left
        curr2 = right
        while curr2:
            nxt1 = curr1.next
            nxt2 = curr2.next

            curr1.next = curr2
            curr2.next = nxt1

            curr1 = nxt1
            curr2 = nxt2
        
        

            


