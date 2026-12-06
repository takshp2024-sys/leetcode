from collections import Counter

class Solution:
    def originalDigits(self, s: str) -> str:
        counts = Counter(s)
        
        # Array to store the frequency of each digit
        digits = [0] * 10
        
        # Unique letters
        digits[0] = counts['z']
        digits[2] = counts['w']
        digits[4] = counts['u']
        digits[6] = counts['x']
        digits[8] = counts['g']
        
        # Deduced letters
        digits[3] = counts['h'] - digits[8]
        digits[5] = counts['f'] - digits[4]
        digits[7] = counts['s'] - digits[6]
        digits[1] = counts['o'] - digits[0] - digits[2] - digits[4]
        digits[9] = counts['i'] - digits[5] - digits[6] - digits[8]
        
        # Build the result string
        result = []
        for i in range(10):
            if digits[i] > 0:
                result.append(str(i) * digits[i])
                
        return "".join(result)