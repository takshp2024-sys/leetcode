from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        # Base case: if p is longer than s, no anagram can exist
        if len(p) > len(s):
            return []
            
        p_count = Counter(p)
        s_count = Counter()
        
        result = []
        left = 0
        
        for right in range(len(s)):
            # Add the current character to the window
            s_count[s[right]] += 1
            
            # If the window size exceeds len(p), remove the leftmost character
            if right - left + 1 > len(p):
                s_count[s[left]] -= 1
                if s_count[s[left]] == 0:
                    del s_count[s[left]]
                left += 1
                
            # If the window matches the frequency of p, we found an anagram
            if s_count == p_count:
                result.append(left)
                
        return result