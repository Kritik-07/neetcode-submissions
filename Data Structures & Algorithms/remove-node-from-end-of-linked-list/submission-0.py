# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            length+=1
            curr = curr.next

        nxt = None
        prev = head
        curr = head
        i = 0
        while curr:
            if i == (length - n):
                if i ==0:
                    head = curr.next
                    break
                prev.next = curr.next
                break
            i+=1
            prev = curr
            curr = curr.next
        return head