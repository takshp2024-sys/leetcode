import random

class Solution:

    def __init__(self, nums: List[int]):
        # Store the original configuration
        self.original = list(nums)
        # Create a working copy for shuffling
        self.array = list(nums)

    def reset(self) -> List[int]:
        # Reset the working array to the original configuration
        self.array = list(self.original)
        return self.array

    def shuffle(self) -> List[int]:
        # Fisher-Yates Shuffle
        n = len(self.array)
        for i in range(n):
            # Pick a random index from i to n-1
            j = random.randint(i, n - 1)
            # Swap elements at i and j
            self.array[i], self.array[j] = self.array[j], self.array[i]
            
        return self.array