class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack = []
        # k_val represents the candidate for 'nums[k]' (the '2' in the pattern)
        # Initialize it to negative infinity since we haven't found any '2' yet
        k_val = float('-inf')
        
        # Iterate from right to left
        for num in reversed(nums):
            # If we find a number smaller than our '2', we found the '1' of the pattern
            if num < k_val:
                return True
                
            # While the stack is not empty and the current number is greater than the top of the stack
            # The popped elements can serve as the '2' (nums[k]) for this current number (which will be '3')
            while stack and stack[-1] < num:
                k_val = stack.pop()
                
            # Push the current number as a candidate for '3'
            stack.append(num)
            
        return False