import random
from collections import defaultdict

class Solution:

    def __init__(self, nums: List[int]):
        # Dictionary to store the indices for each value
        self.index_map = defaultdict(list)
        for i, num in enumerate(nums):
            self.index_map[num].append(i)

    def pick(self, target: int) -> int:
        # Retrieve the list of indices for the target
        indices = self.index_map[target]
        # Return a random index from the list in O(1) time
        return random.choice(indices)