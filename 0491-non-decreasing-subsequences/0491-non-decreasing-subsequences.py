class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        res: list[list[int]] = []
        path: list[int] = []

        def backtrack(start: int) -> None:
            if len(path) >= 2:
                res.append(path.copy())

            used: set[int] = set()
            for i in range(start, len(nums)):
                val = nums[i]
                if val in used:
                    continue
                if path and val < path[-1]:
                    continue

                used.add(val)
                path.append(val)
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return res