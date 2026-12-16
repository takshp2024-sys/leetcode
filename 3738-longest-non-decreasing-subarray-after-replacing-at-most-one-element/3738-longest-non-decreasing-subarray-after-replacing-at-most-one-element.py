from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest non-decreasing subarray ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        # right[i]: length of longest non-decreasing subarray starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Base case: best non-decreasing subarray without replacement (plus 1 if we can extend)
        ans = max(left)
        if ans < n:
            ans += 1

        # Try replacing each interior element nums[i]
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
            else:
                ans = max(ans, max(left[i - 1], right[i + 1]) + 1)

        return ans