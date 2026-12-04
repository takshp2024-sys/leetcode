class Solution:
    def findNthDigit(self, n: int) -> int:
        # Initialize the length of the numbers (1-digit, 2-digit, etc.)
        length = 1
        # Count of numbers with this length (9, 90, 900, ...)
        count = 9
        # The starting number of this length (1, 10, 100, ...)
        start = 1
        
        # Find the block where the nth digit lies
        while n > length * count:
            n -= length * count
            length += 1
            count *= 10
            start *= 10
            
        # Find the exact number containing the nth digit
        # (n - 1) // length gives the offset of the number from 'start'
        target_num = start + (n - 1) // length
        
        # Find the specific digit within the number
        # (n - 1) % length gives the index of the digit in the string representation
        digit_index = (n - 1) % length
        
        return int(str(target_num)[digit_index])