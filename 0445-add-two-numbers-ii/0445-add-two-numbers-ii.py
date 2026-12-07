# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        stack1 = []
        stack2 = []
        
        # Push all digits of l1 onto stack1
        curr = l1
        while curr:
            stack1.append(curr.val)
            curr = curr.next
            
        # Push all digits of l2 onto stack2
        curr = l2
        while curr:
            stack2.append(curr.val)
            curr = curr.next
            
        carry = 0
        head = None
        
        # Process until both stacks are empty and there is no carry left
        while stack1 or stack2 or carry:
            val1 = stack1.pop() if stack1 else 0
            val2 = stack2.pop() if stack2 else 0
            
            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10
            
            # Create a new node for the current digit and insert it at the front
            new_node = ListNode(digit)
            new_node.next = head
            head = new_node
            
        return head