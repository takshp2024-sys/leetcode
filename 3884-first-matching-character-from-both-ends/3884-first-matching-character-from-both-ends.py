class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        
        for i in range(n):
            # Check if the character matches its mirrored counterpart
            if s[i] == s[n - i - 1]:
                return i
                
        return -1