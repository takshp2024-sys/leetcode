class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Create an array to count the frequency of each character in magazine
        char_counts = [0] * 26
        
        # Count characters in magazine
        for char in magazine:
            char_counts[ord(char) - ord('a')] += 1
            
        # Check and decrement counts for ransomNote
        for char in ransomNote:
            idx = ord(char) - ord('a')
            char_counts[idx] -= 1
            # If the count goes below zero, we don't have enough characters
            if char_counts[idx] < 0:
                return False
                
        return True