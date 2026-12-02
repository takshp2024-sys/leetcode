class Solution:
    def getSum(self, a: int, b: int) -> int:
        # Mask to limit the integer to 32 bits (simulate 32-bit signed integer)
        mask = 0xFFFFFFFF
        
        while b != 0:
            # Calculate the carry (AND and shift left)
            carry = (a & b) << 1
            # Calculate the sum without carry (XOR)
            a = (a ^ b) & mask
            # Update b to the carry
            b = carry & mask
            
        # If 'a' is negative in 32-bit representation, convert it back to Python's negative
        # 0x80000000 is the sign bit for 32-bit integers
        return a if a <= 0x7FFFFFFF else ~(a ^ mask)