class Solution:
    def findLUSlength(self, strs: list[str]) -> int:
        def is_subsequence(a: str, b: str) -> bool:
            if len(a) > len(b):
                return False
            i = j = 0
            while i < len(a) and j < len(b):
                if a[i] == b[j]:
                    i += 1
                j += 1
            return i == len(a)

        ans = -1
        for i, s in enumerate(strs):
            if len(s) <= ans:
                continue
            if not any(i != j and is_subsequence(s, t) for j, t in enumerate(strs)):
                ans = len(s)

        return ans