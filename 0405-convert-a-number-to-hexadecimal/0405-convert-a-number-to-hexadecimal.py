class Solution:
    def toHex(self, num: int) -> str:
        # If the number is 0, return "0"
        if num == 0:
            return "0"
            
        # Map for hexadecimal characters
        hex_chars = "0123456789abcdef"
        
        # Mask to handle 32-bit integer representation (especially for negatives)
        mask = 0xFFFFFFFF
        num &= mask
        
        result = []
        
        # A 32-bit integer has exactly 8 hexadecimal digits
        while num > 0:
            # Extract the last 4 bits
            digit = num & 0xF
            # Prepend the corresponding hex character
            result.append(hex_chars[digit])
            # Shift the number right by 4 bits
            num >>= 4
            
        # Since we processed from right to left, reverse the result
        return "".join(reversed(result))