class Solution:
    def lengthLongestPath(self, input: str) -> int:
        # Split the input into lines by newline character
        lines = input.split('\n')
        # stack[depth] will store the total length of the path up to this depth
        stack = [0] * (len(lines) + 1)
        max_length = 0
        
        for line in lines:
            # Count the number of tabs to determine the depth
            depth = line.count('\t')
            # The actual name of the file/directory (remove the tabs)
            name = line[depth:]
            
            # If it's a file (contains a dot), calculate the total path length
            if '.' in name:
                # The path length is the length at the parent depth plus the name length
                # We don't add +1 for the slash here because it's already accounted for in the parent's length
                current_length = stack[depth] + len(name)
                max_length = max(max_length, current_length)
            else:
                # If it's a directory, update the stack for the next depth
                # stack[depth + 1] will store the path length including this directory and a trailing slash
                stack[depth + 1] = stack[depth] + len(name) + 1
                
        return max_length