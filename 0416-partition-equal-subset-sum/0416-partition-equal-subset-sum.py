class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)
        
        # If the total sum is odd, we can't split it into two equal integer sums
        if total_sum % 2 != 0:
            return False
            
        target = total_sum // 2
        
        # dp[i] will be True if a subset with sum i can be formed
        dp = [False] * (target + 1)
        dp[0] = True  # Sum 0 is always possible (empty subset)
        
        for num in nums:
            # Iterate backwards to avoid using the same element multiple times
            for i in range(target, num - 1, -1):
                if dp[i - num]:
                    dp[i] = True
                    
        return dp[target]