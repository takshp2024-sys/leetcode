class Solution:
    def integerBreak(self, n: int) -> int:
        # Base cases
        if n == 2:
            return 1
        if n == 3:
            return 2
            
        # Calculate the number of 3s and the remainder
        quotient = n // 3
        remainder = n % 3
        
        if remainder == 0:
            return 3 ** quotient
        elif remainder == 1:
            # We need to replace one '3' and the '1' with two '2's (3+1 = 2+2)
            return 3 ** (quotient - 1) * 4
        else: # remainder == 2
            return 3 ** quotient * 2