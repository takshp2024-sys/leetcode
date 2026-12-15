class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [-1] * n
        stack = []
        
        # Iterate 2*n times to simulate the circular array
        for i in range(2 * n):
            # Current element index in the original array
            curr_idx = i % n
            curr_val = nums[curr_idx]
            
            # While stack is not empty and current value is greater than the value at stack's top
            while stack and curr_val > nums[stack[-1]]:
                # We found the next greater element for the index at stack's top
                result[stack.pop()] = curr_val
                
            # Only push indices from the first pass to avoid duplicates
            if i < n:
                stack.append(curr_idx)
                
        return result