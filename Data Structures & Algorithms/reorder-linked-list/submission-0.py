# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        firstHalfHead = head
        
        slower = head
        faster = head.next
        while faster and faster.next:
            faster = faster.next.next
            slower = slower.next

        current = slower.next
        prev = slower.next = None
        while current:
            temp = current.next
            current.next = prev
            prev = current
            current = temp
        
        secondHalfHead = prev
        while firstHalfHead and secondHalfHead:
            temp1 = firstHalfHead.next
            temp2 = secondHalfHead.next
            firstHalfHead.next = secondHalfHead
            firstHalfHead = temp1
            secondHalfHead.next = firstHalfHead
            secondHalfHead = temp2
        

