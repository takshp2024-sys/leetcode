class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        result = []
        
        for num in nums:
            # Use the absolute value as the index (1-based to 0-based)
            index = abs(num) - 1
            
            # If the value at the index is positive, it's the first time we see this number
            if nums[index] > 0:
                # Mark as visited by negating it
                nums[index] = -nums[index]
            else:
                # If it's already negative, we've seen this number before
                result.append(abs(num))
                
        return result