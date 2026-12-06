"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr = head
        
        while curr:
            if curr.child:
                # Find the tail of the child list
                child_tail = curr.child
                while child_tail.next:
                    child_tail = child_tail.next
                    
                # Connect the tail of the child list to curr.next
                child_tail.next = curr.next
                if curr.next:
                    curr.next.prev = child_tail
                    
                # Connect curr to the head of the child list
                curr.next = curr.child
                curr.child.prev = curr
                
                # Remove the child pointer
                curr.child = None
                
            # Move to the next node
            curr = curr.next
            
        return head