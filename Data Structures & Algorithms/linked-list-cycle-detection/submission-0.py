# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        turtle = head
        rabbit = head.next
        while rabbit is not None:
            if rabbit is turtle:
                return True
            rabbit = rabbit.next
            if rabbit is None:
                return False
            rabbit= rabbit.next
            turtle = turtle.next
        return False