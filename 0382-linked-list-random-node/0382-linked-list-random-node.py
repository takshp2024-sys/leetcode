import random

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def __init__(self, head: Optional[ListNode]):
        self.head = head

    def getRandom(self) -> int:
        scope = 1
        chosen_val = self.head.val
        current = self.head
        
        while current:
            # With probability 1/scope, update the chosen value
            if random.random() < 1.0 / scope:
                chosen_val = current.val
            scope += 1
            current = current.next
            
        return chosen_val