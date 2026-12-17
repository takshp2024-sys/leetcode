class Solution:
    def countArrangement(self, n: int) -> int:
        # Precompute valid numbers (1..n) for each 1-indexed position (1..n)
        candidates = {
            pos: [
                num for num in range(1, n + 1)
                if num % pos == 0 or pos % num == 0
            ]
            for pos in range(1, n + 1)
        }

        used = [False] * (n + 1)

        def backtrack(pos: int) -> int:
            if pos > n:
                return 1

            total = 0
            for num in candidates[pos]:
                if not used[num]:
                    used[num] = True
                    total += backtrack(pos + 1)
                    used[num] = False
            return total

        return backtrack(1)