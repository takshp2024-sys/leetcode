class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False
            
        total = 1  # 1 is always a proper divisor
        
        # Iterate up to the square root of num
        i = 2
        while i * i <= num:
            if num % i == 0:
                total += i
                # If i and num // i are different, add both
                if i != num // i:
                    total += num // i
            i += 1
            
        return total == num