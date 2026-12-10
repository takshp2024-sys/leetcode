class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # Map each number to its current index in nums
        val_to_index = {val: i for i, val in enumerate(nums)}
        
        for old_val, new_val in operations:
            # Find the index of the old value
            idx = val_to_index[old_val]
            
            # Update the array
            nums[idx] = new_val
            
            # Update the hash map
            del val_to_index[old_val]
            val_to_index[new_val] = idx
            
        return nums