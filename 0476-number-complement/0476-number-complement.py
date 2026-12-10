class Solution:
    def findComplement(self, num: int) -> int:
        # Find the bit length of the number
        bit_length = num.bit_length()
        
        # Create a mask with all 1s of the same length
        # (1 << bit_length) gives a number with a single 1 followed by zeros
        # Subtracting 1 makes all those bits 1s
        mask = (1 << bit_length) - 1
        
        # XOR num with the mask flips all its bits
        return num ^ mask