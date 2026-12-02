class Solution:
    def getMoneyAmount(self, n: int) -> int:
        # dp[i][j] represents the minimum money needed to guarantee a win for range [i, j]
        dp = [[0] * (n + 1) for _ in range(n + 1)]
        
        # Iterate over all possible lengths of the range
        for length in range(2, n + 1):
            for i in range(1, n - length + 2):
                j = i + length - 1
                dp[i][j] = float('inf')
                
                # Try every possible guess 'k' in the range [i, j]
                for k in range(i, j):
                    # The cost is k + the maximum cost of the two remaining subproblems
                    cost = k + max(dp[i][k-1], dp[k+1][j])
                    dp[i][j] = min(dp[i][j], cost)
                    
        return dp[1][n]