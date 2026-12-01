# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        if the question only asks for the head to be returned, we can just check if there are at least
        'n' nodes after the head, if not, then the result must be the head?
        """
        p1 = head

        # move p1 n spaces
        for _ in range(0, n, 1):
            if p1.next:
                p1 = p1.next
            else:
                return head.next
        
        # start moving p2 until p1 reaches the end
        p2 = head
        dummy = None

        while p1:
            p1 = p1.next
            dummy = p2
            p2 = p2.next    
        dummy.next = p2.next
        return head
        
