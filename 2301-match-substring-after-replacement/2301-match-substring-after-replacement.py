class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # Build a set of valid direct replacements for each character
        valid_replacements = {}
        for old, new in mappings:
            if old not in valid_replacements:
                valid_replacements[old] = set()
            valid_replacements[old].add(new)
            
        n = len(s)
        m = len(sub)
        
        # Slide a window of size m over s
        for i in range(n - m + 1):
            is_match = True
            for j in range(m):
                sub_char = sub[j]
                s_char = s[i + j]
                
                # The character matches if it's the same, or if it's a valid direct replacement
                if sub_char != s_char:
                    if sub_char not in valid_replacements or s_char not in valid_replacements[sub_char]:
                        is_match = False
                        break
            if is_match:
                return True
                
        return False