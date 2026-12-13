class Solution:
    def replaceDigits(self, s: str) -> str:
        # Convert string to list to allow in-place modification
        chars = list(s)
        
        for i in range(1, len(chars), 2):
            # Get the character to shift and the shift amount
            char = chars[i - 1]
            shift_amount = int(chars[i])
            
            # Perform the shift and replace the digit
            chars[i] = chr(ord(char) + shift_amount)
            
        return "".join(chars)