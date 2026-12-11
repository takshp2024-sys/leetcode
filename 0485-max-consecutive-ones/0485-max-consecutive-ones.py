class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count = 0
        current_count = 0
        
        for num in nums:
            if num == 1:
                # Extend the current streak
                current_count += 1
                # Update the maximum
                max_count = max(max_count, current_count)
            else:
                # Reset the current streak when we hit a 0
                current_count = 0
                
        return max_count