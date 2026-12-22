from functools import lru_cache

class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        @lru_cache(None)
        def dp(l: int, r: int, k: int) -> int:
            if l > r:
                return 0

            # Merge any immediate duplicates at the start of [l, r]
            while l < r and boxes[l + 1] == boxes[l]:
                l += 1
                k += 1

            # Option 1: pop the current run of (k + 1) boxes immediately
            ans = (k + 1) * (k + 1) + dp(l + 1, r, 0)

            # Option 2: clear [l + 1, m - 1] and merge boxes[l] with boxes[m]
            for m in range(l + 1, r + 1):
                if boxes[m] == boxes[l]:
                    candidate = dp(l + 1, m - 1, 0) + dp(m, r, k + 1)
                    if candidate > ans:
                        ans = candidate

            return ans

        return dp(0, len(boxes) - 1, 0)