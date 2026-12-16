import random

class Solution:
    def __init__(self, m: int, n: int):
        self.m = m
        self.n = n
        self.total = m * n
        self.rem = self.total
        self.mp: dict[int, int] = {}

    def flip(self) -> list[int]:
        self.rem -= 1
        idx = random.randrange(self.rem + 1)

        actual = self.mp.get(idx, idx)
        tail = self.mp.get(self.rem, self.rem)
        self.mp[idx] = tail

        return [actual // self.n, actual % self.n]

    def reset(self) -> None:
        self.mp.clear()
        self.rem = self.total