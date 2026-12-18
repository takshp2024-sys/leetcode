from collections import deque

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        prefixNums = [0] * (n + 1)
        prefixCost = [0] * (n + 1)
        for i in range(n):
            prefixNums[i + 1] = prefixNums[i] + nums[i]
            prefixCost[i + 1] = prefixCost[i] + cost[i]
        
        INF = float('inf')
        dp = [[INF] * (n + 1) for _ in range(n + 1)]
        dp[0][0] = 0
        
        for m in range(1, n + 1):
            hull = deque()
            for i in range(m, n + 1):
                j = i - 1
                if dp[j][m - 1] < INF:
                    new_m = -prefixCost[j]
                    new_b = dp[j][m - 1]
                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]
                        if (b2 - b1) * (m2 - new_m) >= (new_b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break
                    hull.append((new_m, new_b))
                
                if hull:
                    A_i = prefixNums[i] + k * m
                    while len(hull) >= 2:
                        m1, b1 = hull[0]
                        m2, b2 = hull[1]
                        if m1 * A_i + b1 >= m2 * A_i + b2:
                            hull.popleft()
                        else:
                            break
                    m_best, b_best = hull[0]
                    dp[i][m] = A_i * prefixCost[i] + m_best * A_i + b_best
        
        return min(dp[n][m] for m in range(1, n + 1))