class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        result = []
        carry = 0
        
        # Pointers starting from the end of both strings
        i, j = len(num1) - 1, len(num2) - 1
        
        # Loop as long as there are digits to process or a carry remains
        while i >= 0 or j >= 0 or carry:
            # Get the digit from num1, or 0 if we've run out
            digit1 = ord(num1[i]) - ord('0') if i >= 0 else 0
            # Get the digit from num2, or 0 if we've run out
            digit2 = ord(num2[j]) - ord('0') if j >= 0 else 0
            
            # Calculate the total sum
            total = digit1 + digit2 + carry
            
            # The current digit is the remainder of total divided by 10
            result.append(str(total % 10))
            # The carry is the integer division of total by 10
            carry = total // 10
            
            # Move pointers left
            i -= 1
            j -= 1
            
        # The result was built from right to left, so we reverse it
        return "".join(reversed(result))