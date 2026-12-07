import bisect

class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        # Create a sorted list of tuples: (start_time, original_index)
        starts = sorted((interval[0], i) for i, interval in enumerate(intervals))
        
        # Extract just the start times for binary search
        start_times = [s[0] for s in starts]
        
        result = []
        for start, end in intervals:
            # Find the first start time that is >= end
            idx = bisect.bisect_left(start_times, end)
            
            if idx < len(start_times):
                # We found a valid right interval, get its original index
                result.append(starts[idx][1])
            else:
                # No right interval exists
                result.append(-1)
                
        return result