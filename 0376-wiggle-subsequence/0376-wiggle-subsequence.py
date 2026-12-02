class Solution:
    def wiggleMaxLength(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)
            
        # up tracks the length of the longest wiggle subsequence ending with an upward trend
        # down tracks the length of the longest wiggle subsequence ending with a downward trend
        up = 1
        down = 1
        
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                # If the current difference is positive, it can extend a sequence that was previously going down
                up = down + 1
            elif nums[i] < nums[i - 1]:
                # If the current difference is negative, it can extend a sequence that was previously going up
                down = up + 1
            # If nums[i] == nums[i - 1], we just ignore it (it doesn't help extend the wiggle)
                
        return max(up, down)