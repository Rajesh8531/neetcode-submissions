# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        slower = head.next
        faster = slower.next
        while slower is not None and faster is not None:
            if slower.val == faster.val:
                return True
            slower = slower.next
            faster = faster.next
            if faster is None:
                return False
            faster = faster.next
        return False