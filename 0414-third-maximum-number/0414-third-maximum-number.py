class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        # Initialize the three maximums with negative infinity
        first = float('-inf')
        second = float('-inf')
        third = float('-inf')
        
        for num in nums:
            # Skip if the number is already one of the maximums
            if num == first or num == second or num == third:
                continue
                
            if num > first:
                # Shift the current maximums down
                third = second
                second = first
                first = num
            elif num > second:
                # Shift the second and third maximums down
                third = second
                second = num
            elif num > third:
                # Update the third maximum
                third = num
                
        # If the third maximum was updated, return it. Otherwise, return the first (maximum).
        return third if third != float('-inf') else first