class Solution:
    def longestPalindrome(self, s: str) -> int:
        # Count the frequency of each character
        char_counts = {}
        for char in s:
            char_counts[char] = char_counts.get(char, 0) + 1
            
        length = 0
        has_odd = False
        
        for count in char_counts.values():
            # Add the largest even number less than or equal to count
            length += (count // 2) * 2
            # If there's an odd count, we can potentially place one in the center
            if count % 2 == 1:
                has_odd = True
                
        # If there is at least one odd count, we can add 1 to the length for the center character
        if has_odd:
            length += 1
            
        return length