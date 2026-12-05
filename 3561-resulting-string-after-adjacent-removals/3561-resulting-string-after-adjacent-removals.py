class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        
        for char in s:
            if stack:
                # Calculate the absolute difference in their ASCII values
                diff = abs(ord(char) - ord(stack[-1]))
                # They are consecutive if the difference is 1, or 25 (for 'a' and 'z')
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(char)
            
        return "".join(stack)