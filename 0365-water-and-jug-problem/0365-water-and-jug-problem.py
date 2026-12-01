import math

class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        # If the target is greater than the sum of both jugs, it's impossible
        if target > x + y:
            return False
            
        # The target must be a multiple of the GCD of x and y
        return target % math.gcd(x, y) == 0