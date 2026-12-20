class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0

        # 1. Contribution of each element as a subarray MAXIMUM
        # Use strict '>' on left and '>=' on right to avoid double-counting duplicates.
        stack = []
        for i in range(n + 1):
            curr = nums[i] if i < n else float("inf")
            while stack and nums[stack[-1]] < curr:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i
                count = (mid - left) * (right - mid)
                total += nums[mid] * count
            stack.append(i)

        # 2. Subtract contribution of each element as a subarray MINIMUM
        # Use strict '<' on left and '<=' on right to avoid double-counting duplicates.
        stack = []
        for i in range(n + 1):
            curr = nums[i] if i < n else float("-inf")
            while stack and nums[stack[-1]] > curr:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                right = i
                count = (mid - left) * (right - mid)
                total -= nums[mid] * count
            stack.append(i)

        return total