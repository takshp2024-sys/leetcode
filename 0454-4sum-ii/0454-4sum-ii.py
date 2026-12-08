class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        # Dictionary to store the frequency of sums of pairs from nums1 and nums2
        sum_map = {}
        
        # Calculate all possible sums of nums1[i] + nums2[j]
        for a in nums1:
            for b in nums2:
                sum_map[a + b] = sum_map.get(a + b, 0) + 1
                
        count = 0
        
        # Calculate all possible sums of nums3[k] + nums4[l]
        # and check if the negation exists in the map
        for c in nums3:
            for d in nums4:
                target = -(c + d)
                if target in sum_map:
                    count += sum_map[target]
                    
        return count