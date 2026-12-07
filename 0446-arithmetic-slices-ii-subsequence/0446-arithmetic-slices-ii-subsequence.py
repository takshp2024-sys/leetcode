class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        n = len(nums)
        # dp[i] is a dict mapping difference -> count of arithmetic subsequences ending at i
        dp = [{} for _ in range(n)]
        total_count = 0
        
        for i in range(n):
            for j in range(i):
                diff = nums[i] - nums[j]
                
                # Count of subsequences ending at j with this difference
                count_j = dp[j].get(diff, 0)
                
                # Add to the total count (these are subsequences of length >= 3)
                total_count += count_j
                
                # Update dp[i][diff] with the new subsequences
                # The count_j subsequences are extended, and we also add the new pair (j, i)
                dp[i][diff] = dp[i].get(diff, 0) + count_j + 1
                
        return total_count