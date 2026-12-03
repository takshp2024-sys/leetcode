class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        result = 0
        # XOR all characters in s
        for char in s:
            result ^= ord(char)
        # XOR all characters in t
        for char in t:
            result ^= ord(char)
            
        # The remaining value is the ASCII code of the extra character
        return chr(result)