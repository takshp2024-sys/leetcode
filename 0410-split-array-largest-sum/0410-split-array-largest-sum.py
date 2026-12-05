class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        left = max(nums)
        right = sum(nums)
        
        while left < right:
            mid = (left + right) // 2
            
            # Check if we can split the array into at most k subarrays
            # such that each subarray sum is <= mid
            current_sum = 0
            subarrays = 1
            
            for num in nums:
                if current_sum + num > mid:
                    subarrays += 1
                    current_sum = num
                else:
                    current_sum += num
                    
            if subarrays <= k:
                # If we can do it with 'mid', try a smaller maximum
                right = mid
            else:
                # If we need more than k subarrays, 'mid' is too small
                left = mid + 1
                
        return left