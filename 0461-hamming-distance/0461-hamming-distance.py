class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        # XOR x and y to find differing bits
        xor_val = x ^ y
        distance = 0
        
        # Count the number of set bits in the XOR result
        while xor_val:
            # Clear the lowest set bit and increment the count
            xor_val = xor_val & (xor_val - 1)
            distance += 1
            
        return distance