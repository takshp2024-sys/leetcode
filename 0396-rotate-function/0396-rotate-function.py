class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        
        # Calculate F(0)
        f = 0
        for i in range(n):
            f += i * nums[i]
            
        max_f = f
        
        # Calculate F(1) to F(n-1) using the recurrence relation
        # F(k) = F(k-1) + sum - n * nums[n-k]
        for k in range(1, n):
            f = f + total_sum - n * nums[n - k]
            max_f = max(max_f, f)
            
        return max_f