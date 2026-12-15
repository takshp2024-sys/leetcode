class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
            
        # Determine the sign
        negative = num < 0
        num = abs(num)
        
        digits = []
        while num > 0:
            # Get the remainder (base 7 digit)
            digits.append(str(num % 7))
            num //= 7
            
        # Reverse the digits and join
        result = "".join(reversed(digits))
        
        return "-" + result if negative else result