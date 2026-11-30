class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        # n must be positive
        # n & (n - 1) == 0 checks if n is a power of 2
        # n & 0x55555555 checks if the set bit is at an even position
        return n > 0 and (n & (n - 1)) == 0 and (n & 0x55555555) != 0