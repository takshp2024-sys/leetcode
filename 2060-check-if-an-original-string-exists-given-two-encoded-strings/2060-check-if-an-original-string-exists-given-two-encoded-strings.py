from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_numbers(s: str, idx: int):
            res = []
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit() and k - idx < 3:
                val = val * 10 + int(s[k])
                k += 1
                res.append((val, k))
            return res

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if i < n1 and s1[i].isdigit():
                for val, next_i in parse_numbers(s1, i):
                    if dfs(next_i, j, diff + val):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                for val, next_j in parse_numbers(s2, j):
                    if dfs(i, next_j, diff - val):
                        return True
                return False

            if diff > 0:
                return j < n2 and dfs(i, j + 1, diff - 1)
            if diff < 0:
                return i < n1 and dfs(i + 1, j, diff + 1)

            return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)