class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        # dp[j] tracks the longest palindromic subsequence for current i up to j
        dp = [0] * n

        for i in range(n - 1, -1, -1):
            dp[i] = 1
            prev_diag = 0  # corresponds to dp[i + 1][j - 1]
            for j in range(i + 1, n):
                temp = dp[j]  # save dp[i + 1][j] before overwriting
                if s[i] == s[j]:
                    dp[j] = 2 + prev_diag
                else:
                    dp[j] = max(dp[j], dp[j - 1])
                prev_diag = temp

        return dp[n - 1]