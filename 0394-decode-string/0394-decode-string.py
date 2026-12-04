class Solution:
    def decodeString(self, s: str) -> str:
        count_stack = []
        string_stack = []
        
        current_num = 0
        current_str = ""
        
        for char in s:
            if char.isdigit():
                # Build the multi-digit number
                current_num = current_num * 10 + int(char)
            elif char == '[':
                # Push the current state to the stacks
                count_stack.append(current_num)
                string_stack.append(current_str)
                # Reset for the new inner string
                current_num = 0
                current_str = ""
            elif char == ']':
                # Pop the previous state and construct the new string
                count = count_stack.pop()
                prev_str = string_stack.pop()
                current_str = prev_str + current_str * count
            else:
                # It's a letter, just append it
                current_str += char
                
        return current_str