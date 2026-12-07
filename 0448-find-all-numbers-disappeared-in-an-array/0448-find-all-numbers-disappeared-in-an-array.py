class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        result = []
        
        for num in nums:
            # Use the absolute value as the index (0-based)
            index = abs(num) - 1
            # If the value at this index is positive, mark it as seen by negating it
            if nums[index] > 0:
                nums[index] = -nums[index]
                
        # Any index that still has a positive value corresponds to a missing number
        for i in range(len(nums)):
            if nums[i] > 0:
                result.append(i + 1)
                
        return result