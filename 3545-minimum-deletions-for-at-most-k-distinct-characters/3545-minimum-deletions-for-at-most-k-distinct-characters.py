from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        if len(freq) <= k:
            return 0

        counts = sorted(freq.values())
        removals = len(freq) - k
        return sum(counts[:removals])