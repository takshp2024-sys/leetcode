import bisect
import random

class Solution:

    def __init__(self, rects: list[list[int]]):
        self.rects = rects
        self.prefix: list[int] = []
        total = 0

        for a, b, x, y in rects:
            count = (x - a + 1) * (y - b + 1)
            total += count
            self.prefix.append(total)

        self.total = total

    def pick(self) -> list[int]:
        target = random.randint(1, self.total)
        rect_idx = bisect.bisect_left(self.prefix, target)

        a, b, x, _ = self.rects[rect_idx]
        prev_total = self.prefix[rect_idx - 1] if rect_idx > 0 else 0
        offset = target - prev_total - 1

        width = x - a + 1
        u = a + (offset % width)
        v = b + (offset // width)
        return [u, v]