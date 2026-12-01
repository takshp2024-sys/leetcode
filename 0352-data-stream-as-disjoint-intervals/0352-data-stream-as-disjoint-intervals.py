class SummaryRanges:

    def __init__(self):
        # Store intervals as a list of [start, end]
        self.intervals = []

    def addNum(self, value: int) -> None:
        # If the number is already covered by an existing interval, do nothing
        for start, end in self.intervals:
            if start <= value <= end:
                return
                
        # Find the correct position to insert the new interval
        new_interval = [value, value]
        merged_intervals = []
        i = 0
        n = len(self.intervals)
        
        # Add all intervals that end before the new value - 1
        while i < n and self.intervals[i][1] < value - 1:
            merged_intervals.append(self.intervals[i])
            i += 1
            
        # Merge intervals that overlap or are adjacent to the new value
        while i < n and self.intervals[i][0] <= value + 1:
            new_interval[0] = min(new_interval[0], self.intervals[i][0])
            new_interval[1] = max(new_interval[1], self.intervals[i][1])
            i += 1
            
        merged_intervals.append(new_interval)
        
        # Add the remaining intervals
        while i < n:
            merged_intervals.append(self.intervals[i])
            i += 1
            
        self.intervals = merged_intervals

    def getIntervals(self) -> List[List[int]]:
        return self.intervals