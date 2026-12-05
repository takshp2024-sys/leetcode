class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return 0
            
        total_slices = 0
        current_slices = 0
        
        for i in range(2, n):
            # Check if the current three elements form an arithmetic sequence
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                # If so, the number of arithmetic slices ending at i is one more than at i-1
                current_slices += 1
                total_slices += current_slices
            else:
                # Reset the counter if the sequence breaks
                current_slices = 0
                
        return total_slices