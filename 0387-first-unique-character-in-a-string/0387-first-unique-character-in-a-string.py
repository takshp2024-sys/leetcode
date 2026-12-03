class Solution:
    def firstUniqChar(self, s: str) -> int:
        # Count the frequency of each character
        counts = {}
        for char in s:
            counts[char] = counts.get(char, 0) + 1
            
        # Find the first character with a frequency of 1
        for i, char in enumerate(s):
            if counts[char] == 1:
                return i
                
        return -1