class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        
        for digit in num:
            # While we can remove digits and the current digit is smaller than the top of the stack
            while k > 0 and stack and stack[-1] > digit:
                stack.pop()
                k -= 1
            stack.append(digit)
            
        # If there are still digits to remove, remove them from the end
        if k > 0:
            stack = stack[:-k]
            
        # Remove leading zeros
        result = "".join(stack).lstrip('0')
        
        # If the result is empty, return "0"
        return result if result else "0"