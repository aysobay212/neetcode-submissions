# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        p1 = head
        if p1 and p1.next:
            p2 = head.next
        else:
            return False
        
        while p1 and p2 and p2.next and p2.next.next: # length 1 or less
            if p1 == p2: # cycle exist
                return True 
            else:
                p1 = p1.next
                p2 = p2.next.next
        return False
                