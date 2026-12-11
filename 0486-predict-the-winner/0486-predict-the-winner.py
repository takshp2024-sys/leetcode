class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        n = len(nums)
        
        # dp[i][j] will store the maximum score difference (current player - other player)
        # for the subarray nums[i...j]
        dp = [[0] * n for _ in range(n)]
        
        # Base case: when there's only one element, the current player takes it
        for i in range(n):
            dp[i][i] = nums[i]
            
        # Fill the DP table for subarrays of increasing length
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                # The current player can either take the left or the right element
                dp[i][j] = max(nums[i] - dp[i+1][j], nums[j] - dp[i][j-1])
                
        # Player 1 wins if the maximum difference is >= 0
        return dp[0][n-1] >= 0