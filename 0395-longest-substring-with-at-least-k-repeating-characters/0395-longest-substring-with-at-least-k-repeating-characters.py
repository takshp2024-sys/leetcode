class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        # Base case: if the string length is less than k, it's impossible to have a valid substring
        if len(s) < k:
            return 0
            
        # Count the frequency of each character in the current string
        char_counts = {}
        for char in s:
            char_counts[char] = char_counts.get(char, 0) + 1
            
        # Find the first character that appears fewer than k times
        for i, char in enumerate(s):
            if char_counts[char] < k:
                # This character splits the string into two parts.
                # We recursively find the answer for the left and right parts.
                return max(self.longestSubstring(s[:i], k), self.longestSubstring(s[i+1:], k))
                
        # If all characters appear at least k times, the entire string is valid
        return len(s)