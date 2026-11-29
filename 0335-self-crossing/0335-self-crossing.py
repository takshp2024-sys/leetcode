class Solution:
    def isSelfCrossing(self, distance: List[int]) -> bool:
        # We only need to check the current segment against the segments 
        # from 3, 4, and 5 steps ago.
        for i in range(3, len(distance)):
            # Case 1: Current line crosses the line 3 steps ago
            # e.g., [2, 1, 1, 2]
            if distance[i] >= distance[i-2] and distance[i-1] <= distance[i-3]:
                return True
                
            # Case 2: Current line crosses the line 4 steps ago (with specific overlap)
            # e.g., [1, 1, 2, 1, 1]
            if i >= 4 and distance[i-1] == distance[i-3] and distance[i] + distance[i-4] >= distance[i-2]:
                return True
                
            # Case 3: Current line crosses the line 5 steps ago (with specific overlap)
            # e.g., [1, 1, 2, 2, 1, 1] or [3, 3, 3, 2, 1, 1]
            if i >= 5 and distance[i-2] > distance[i-4] and distance[i] + distance[i-4] >= distance[i-2] \
               and distance[i-1] <= distance[i-3] and distance[i-1] + distance[i-5] >= distance[i-3]:
                return True
                
        return False