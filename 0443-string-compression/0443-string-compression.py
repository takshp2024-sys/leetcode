class Solution:
    def compress(self, chars: List[str]) -> int:
        write = 0
        read = 0
        n = len(chars)
        
        while read < n:
            char = chars[read]
            count = 0
            
            # Count the consecutive occurrences of the current character
            while read < n and chars[read] == char:
                read += 1
                count += 1
                
            # Write the character
            chars[write] = char
            write += 1
            
            # If count is greater than 1, write its digits
            if count > 1:
                # Convert the count to a string and write each digit
                for digit in str(count):
                    chars[write] = digit
                    write += 1
                    
        return write