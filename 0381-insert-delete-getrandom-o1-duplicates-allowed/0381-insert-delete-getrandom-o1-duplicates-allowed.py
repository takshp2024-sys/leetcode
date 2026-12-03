import random
from collections import defaultdict

class RandomizedCollection:

    def __init__(self):
        self.nums = []
        self.val_to_indices = defaultdict(set)

    def insert(self, val: int) -> bool:
        is_new = len(self.val_to_indices[val]) == 0
        self.val_to_indices[val].add(len(self.nums))
        self.nums.append(val)
        return is_new

    def remove(self, val: int) -> bool:
        if len(self.val_to_indices[val]) == 0:
            return False
            
        # Get an arbitrary index of the value to remove
        remove_idx = self.val_to_indices[val].pop()
        last_idx = len(self.nums) - 1
        
        # If the element to remove is not the last element, swap them
        if remove_idx != last_idx:
            last_val = self.nums[-1]
            # Replace the removed element with the last element
            self.nums[remove_idx] = last_val
            # Update the indices for last_val
            self.val_to_indices[last_val].remove(last_idx)
            self.val_to_indices[last_val].add(remove_idx)
            
        # Remove the last element from the list
        self.nums.pop()
        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)