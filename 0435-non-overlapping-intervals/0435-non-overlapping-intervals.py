class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
            
        # Sort intervals by their end times
        intervals.sort(key=lambda x: x[1])
        
        # Keep track of the end time of the last kept interval
        prev_end = float('-inf')
        kept = 0
        
        for start, end in intervals:
            # If the current interval starts at or after the previous end, it doesn't overlap
            if start >= prev_end:
                kept += 1
                prev_end = end
                
        # The number of intervals to remove is the total minus the number we can keep
        return len(intervals) - kept