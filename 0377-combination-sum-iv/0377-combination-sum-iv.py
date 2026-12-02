class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        # dp[i] will store the number of ways to sum up to i
        dp = [0] * (target + 1)
        dp[0] = 1  # Base case: 1 way to make 0
        
        # Iterate through all amounts from 1 to target
        for i in range(1, target + 1):
            # Try adding each number in nums
            for num in nums:
                if i >= num:
                    dp[i] += dp[i - num]
                    
        return dp[target]