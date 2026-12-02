class Solution:
    def superPow(self, a: int, b: List[int]) -> int:
        MOD = 1337
        
        def powmod(base, exp):
            # Standard modular exponentiation
            result = 1
            base = base % MOD
            while exp > 0:
                if exp % 2 == 1:
                    result = (result * base) % MOD
                base = (base * base) % MOD
                exp //= 2
            return result
            
        result = 1
        a = a % MOD
        
        for digit in b:
            # Update result: (a^previous_exponent)^10 * a^digit
            result = (powmod(result, 10) * powmod(a, digit)) % MOD
            
        return result