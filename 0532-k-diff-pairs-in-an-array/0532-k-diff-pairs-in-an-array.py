class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        if k < 0:
            return 0
        
        if k == 0:
            from collections import Counter
            count = Counter(nums)
            return sum(1 for v in count.values() if v >= 2)
        
        unique = set(nums)
        result = 0
        for x in unique:
            if x + k in unique:
                result += 1
        return result