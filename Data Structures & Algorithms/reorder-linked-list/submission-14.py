# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


"""
1. split the ll
2. reverse the second half
3. iteratively splice the ll together
return the head 
"""
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None

        fast, slow = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        prev, l2Cur = None, slow.next
        slow.next = None 

        while l2Cur:
            tmp = l2Cur.next
            l2Cur.next = prev
            prev = l2Cur
            l2Cur = tmp

        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first = tmp1
            second = tmp2        
        



        
        

        

        
        