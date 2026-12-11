class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # Earliest index in t matching s[:i + 1]
        pref = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        if pref[-1] != -1:
            return True

        if n == m:
            mismatches = sum(1 for a, b in zip(s, t) if a != b)
            return mismatches <= 1

        # Latest index in t matching s[i:]
        suff = [m] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # Check if replacing s[i] can fit between valid prefix and suffix matches
        for i in range(n):
            prev_t = pref[i - 1] if i > 0 else -1
            next_t = suff[i + 1] if i + 1 < n else m

            if i == 0:
                if next_t != m and next_t >= 1:
                    return True
            elif i == n - 1:
                if prev_t != -1 and prev_t <= m - 2:
                    return True
            else:
                if prev_t != -1 and next_t != m and next_t - prev_t >= 2:
                    return True

        return False