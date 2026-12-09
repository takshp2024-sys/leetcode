class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        # s + s creates a string with all possible rotations of s.
        # If s is formed by repeating a substring, s will appear in the middle of s + s.
        # We slice [1:-1] to avoid matching s at the exact same position.
        return s in (s + s)[1:-1]