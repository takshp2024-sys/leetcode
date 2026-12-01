import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Precompute LCMs
        lcm_ab = a * b // math.gcd(a, b)
        lcm_ac = a * c // math.gcd(a, c)
        lcm_bc = b * c // math.gcd(b, c)
        lcm_abc = lcm_ab * c // math.gcd(lcm_ab, c)
        
        def count_ugly(x: int) -> int:
            # Count how many numbers <= x are divisible by a, b, or c
            return (x // a + x // b + x // c 
                    - x // lcm_ab - x // lcm_ac - x // lcm_bc 
                    + x // lcm_abc)
                    
        left, right = 1, 2 * 10**9
        
        while left < right:
            mid = (left + right) // 2
            if count_ugly(mid) >= n:
                right = mid
            else:
                left = mid + 1
                
        return left