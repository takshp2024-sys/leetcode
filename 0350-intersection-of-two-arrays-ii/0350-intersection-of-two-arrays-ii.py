from collections import Counter

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Count the frequency of elements in nums1
        counts = Counter(nums1)
        result = []
        
        # Iterate through nums2 and check if the element exists in nums1
        for num in nums2:
            if counts[num] > 0:
                result.append(num)
                counts[num] -= 1
                
        return result