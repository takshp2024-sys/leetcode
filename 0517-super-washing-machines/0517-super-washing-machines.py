class Solution:
    def findMinMoves(self, machines: list[int]) -> int:
        total = sum(machines)
        n = len(machines)
        if total % n != 0:
            return -1

        target = total // n
        ans = 0
        running_diff = 0

        for dresses in machines:
            diff = dresses - target
            running_diff += diff
            ans = max(ans, abs(running_diff), diff)

        return ans