class Solution:
    def isValidSerialization(self, preorder: str) -> bool:
        # Start with 1 slot for the root
        slots = 1
        
        for node in preorder.split(','):
            # A new node consumes 1 slot
            slots -= 1
            
            # If slots become negative, it means we have more nodes/leaves 
            # than slots available, which is invalid.
            if slots < 0:
                return False
                
            # A non-null node provides 2 slots for its children
            if node != '#':
                slots += 2
                
        # At the end, all slots must be filled exactly.
        return slots == 0