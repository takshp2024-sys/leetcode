import random

class RandomizedSet:

    def __init__(self):
        # Dictionary to store value -> index mapping
        self.val_to_index = {}
        # List to store the values for O(1) random access
        self.nums = []

    def insert(self, val: int) -> bool:
        if val in self.val_to_index:
            return False
            
        # Add to the end of the list and record its index
        self.val_to_index[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.val_to_index:
            return False
            
        # Get the index of the element to remove
        idx = self.val_to_index[val]
        last_val = self.nums[-1]
        
        # Swap the element with the last element in the list
        self.nums[idx] = last_val
        # Update the index of the last element in the dictionary
        self.val_to_index[last_val] = idx
        
        # Remove the last element from the list and the dictionary
        self.nums.pop()
        del self.val_to_index[val]
        
        return True

    def getRandom(self) -> int:
        # Return a random element from the list
        return random.choice(self.nums)