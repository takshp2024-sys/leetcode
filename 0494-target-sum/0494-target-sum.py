class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total = sum(nums)
        if target + total < 0 or (target + total) % 2 != 0:
            return 0

        pos_sum = (target + total) // 2
        if pos_sum > total:
            return 0

        dp = [0] * (pos_sum + 1)
        dp[0] = 1

        for x in nums:
            for s in range(pos_sum, x - 1, -1):
                dp[s] += dp[s - x]

        return dp[pos_sum]