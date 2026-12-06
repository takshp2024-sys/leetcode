class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = 0
        max_freq = 0
        max_len = 0
        
        for right in range(len(s)):
            # Add the current character to the window
            char = s[right]
            counts[char] = counts.get(char, 0) + 1
            
            # Update the maximum frequency of a single character in the window
            max_freq = max(max_freq, counts[char])
            
            # If the window is invalid (needs more than k replacements), shrink it
            if (right - left + 1) - max_freq > k:
                counts[s[left]] -= 1
                left += 1
                
            # Update the maximum length found so far
            max_len = max(max_len, right - left + 1)
            
        return max_len