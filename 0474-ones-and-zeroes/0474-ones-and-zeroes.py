class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        # dp[i][j] will store the max number of strings that can be formed
        # using at most i zeroes and j ones
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for s in strs:
            zeros = s.count('0')
            ones = len(s) - zeros
            
            # If the string itself exceeds the total available capacity, skip it
            if zeros > m or ones > n:
                continue
                
            # Iterate backwards to avoid using the same string multiple times (0/1 Knapsack)
            for i in range(m, zeros - 1, -1):
                for j in range(n, ones - 1, -1):
                    dp[i][j] = max(dp[i][j], dp[i - zeros][j - ones] + 1)
                    
        return dp[m][n]