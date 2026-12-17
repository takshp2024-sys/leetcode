from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left_len[i]: longest arithmetic subarray ending at i (0 edits)
        left_len = [1] * n
        left_len[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2

        # right_len[i]: longest arithmetic subarray starting at i (0 edits)
        right_len = [1] * n
        right_len[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2

        # Any 3 consecutive elements can form a length-3 arithmetic subarray with 1 edit,
        # and any 0-edit arithmetic subarray of length L can be extended by 1 (up to n).
        ans = min(n, 3)
        for i in range(n):
            ans = max(ans, min(n, left_len[i] + 1))
            ans = max(ans, min(n, right_len[i] + 1))

        # Bridge around index i by replacing nums[i] with nums[i - 1] + d
        for i in range(1, n - 1):
            span = nums[i + 1] - nums[i - 1]
            if span % 2 == 0:
                d = span // 2
                l_contrib = (
                    left_len[i - 1]
                    if (i - 2 >= 0 and nums[i - 1] - nums[i - 2] == d)
                    else 1
                )
                r_contrib = (
                    right_len[i + 1]
                    if (i + 2 < n and nums[i + 2] - nums[i + 1] == d)
                    else 1
                )
                ans = max(ans, l_contrib + 1 + r_contrib)

        return min(n, ans)