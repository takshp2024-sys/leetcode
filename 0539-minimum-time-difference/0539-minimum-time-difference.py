class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        seen = [False] * 1440

        for time in timePoints:
            minutes = int(time[:2]) * 60 + int(time[3:])
            if seen[minutes]:
                return 0
            seen[minutes] = True

        first = prev = -1
        ans = 1440

        for minutes in range(1440):
            if not seen[minutes]:
                continue
            if first == -1:
                first = minutes
            else:
                ans = min(ans, minutes - prev)
            prev = minutes

        # Wrap-around difference across midnight (00:00 / 24:00)
        ans = min(ans, 1440 - prev + first)
        return ans