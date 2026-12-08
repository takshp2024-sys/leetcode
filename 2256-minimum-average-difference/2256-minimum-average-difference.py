class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        
        min_diff = float('inf')
        best_index = 0
        
        for i in range(n):
            prefix_sum += nums[i]
            
            # Average of the first i + 1 elements
            left_avg = prefix_sum // (i + 1)
            
            # Average of the remaining n - i - 1 elements
            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (total_sum - prefix_sum) // (n - i - 1)
                
            # Calculate the absolute difference
            diff = abs(left_avg - right_avg)
            
            # Update the minimum difference and best index
            if diff < min_diff:
                min_diff = diff
                best_index = i
                
        return best_index