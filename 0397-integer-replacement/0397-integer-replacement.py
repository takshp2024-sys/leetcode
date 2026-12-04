class Solution:
    def integerReplacement(self, n: int) -> int:
        ops = 0
        
        while n > 1:
            if n % 2 == 0:
                # If even, divide by 2
                n //= 2
            else:
                # If odd, decide whether to add 1 or subtract 1
                # We choose to add 1 if n % 4 == 3 and n != 3, otherwise subtract 1
                if n % 4 == 3 and n != 3:
                    n += 1
                else:
                    n -= 1
            ops += 1
            
        return ops