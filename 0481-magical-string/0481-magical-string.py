class Solution:
    def magicalString(self, n: int) -> int:
        if n <= 3:
            return 1
            
        # Initialize the string with the known prefix
        s = [1, 2, 2]
        # Pointer to read the group lengths from the string itself
        i = 2
        # The next number to add (alternates between 1 and 2)
        num = 1
        
        while len(s) < n:
            # Get the count from the string
            count = s[i]
            
            # Append 'count' copies of 'num'
            for _ in range(count):
                s.append(num)
                # We can stop early if we've reached the required length
                if len(s) == n:
                    break
                    
            # Flip the number for the next group
            num = 3 - num
            # Move the read pointer
            i += 1
            
        # Count the number of 1's in the first n elements
        return s[:n].count(1)