class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        # max_len[c] stores the maximum length of a consecutive sequence ending with character c
        max_len = [0] * 26
        current_len = 0
        
        for i in range(len(s)):
            if i > 0 and (ord(s[i]) - ord(s[i-1])) % 26 == 1:
                current_len += 1
            else:
                current_len = 1
                
            idx = ord(s[i]) - ord('a')
            # Update the maximum length for the current character
            max_len[idx] = max(max_len[idx], current_len)
            
        return sum(max_len)