# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Edge case: empty list or single node
        if not head or not head.next:
            return head
            
        # Initialize pointers for odd and even lists
        odd = head
        even = head.next
        even_head = even  # Save the head of the even list to connect later
        
        # Rearrange the pointers
        while even and even.next:
            # Link odd nodes together
            odd.next = even.next
            odd = odd.next
            
            # Link even nodes together
            even.next = odd.next
            even = even.next
            
        # Connect the end of the odd list to the head of the even list
        odd.next = even_head
        
        return head