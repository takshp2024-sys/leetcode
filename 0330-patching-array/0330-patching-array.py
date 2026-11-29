class Solution:
    def minPatches(self, nums: List[int], n: int) -> int:
        patches = 0
        miss = 1
        i = 0
        
        while miss <= n:
            if i < len(nums) and nums[i] <= miss:
                # We can use nums[i] to extend the reachable range
                miss += nums[i]
                i += 1
            else:
                # We need to patch the array with the number 'miss'
                miss += miss
                patches += 1
                
        return patches