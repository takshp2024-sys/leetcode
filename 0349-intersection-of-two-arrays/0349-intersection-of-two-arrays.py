class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Convert nums1 to a set
        set1 = set(nums1)
        
        # Use a set to store the result to ensure uniqueness
        result = set()
        
        # Iterate through nums2 and check for common elements
        for num in nums2:
            if num in set1:
                result.add(num)
                
        # Convert the result set to a list
        return list(result)