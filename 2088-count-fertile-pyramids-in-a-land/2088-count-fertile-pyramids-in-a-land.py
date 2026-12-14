class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        
        def count_pyramids(g):
            # dp[i][j] = max height of pyramid with apex at (i, j)
            dp = [[0] * n for _ in range(m)]
            total = 0
            
            # Iterate from bottom to top
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 1:
                        if i == m - 1 or j == 0 or j == n - 1:
                            dp[i][j] = 1
                        else:
                            dp[i][j] = 1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1])
                        # Height h contributes h - 1 valid pyramids (height >= 2)
                        total += dp[i][j] - 1
                        
            return total
            
        # Count pyramids pointing up
        up_count = count_pyramids(grid)
        
        # Count pyramids pointing down by reversing the grid rows
        reversed_grid = grid[::-1]
        down_count = count_pyramids(reversed_grid)
        
        return up_count + down_count