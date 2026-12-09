class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        # Number of tests we can perform
        tests = minutesToTest // minutesToDie
        
        # Number of states a single pig can be in
        base = tests + 1
        
        pigs = 0
        # Find the smallest number of pigs such that base^pigs >= buckets
        while (base ** pigs) < buckets:
            pigs += 1
            
        return pigs