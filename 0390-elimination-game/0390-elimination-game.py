class Solution:
    def lastRemaining(self, n: int) -> int:
        head = 1
        step = 1
        remaining = n
        left_to_right = True
        
        while remaining > 1:
            # If we are going left to right, or the remaining count is odd,
            # the head needs to be updated.
            if left_to_right or remaining % 2 == 1:
                head += step
                
            # Move to the next round
            remaining //= 2
            step *= 2
            left_to_right = not left_to_right
            
        return head