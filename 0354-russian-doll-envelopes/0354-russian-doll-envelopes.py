import bisect

class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        # Sort by width ascending, and if widths are equal, sort by height descending
        envelopes.sort(key=lambda x: (x[0], -x[1]))
        
        # Extract heights
        heights = [h for _, h in envelopes]
        
        # Find the length of the Longest Increasing Subsequence (LIS) of heights
        # using binary search (patience sorting)
        dp = []
        for h in heights:
            # Find the first element in dp that is >= h
            idx = bisect.bisect_left(dp, h)
            
            # If h is larger than all elements in dp, append it
            if idx == len(dp):
                dp.append(h)
            # Otherwise, replace the element at idx with h to maintain a smaller tail
            else:
                dp[idx] = h
                
        return len(dp)