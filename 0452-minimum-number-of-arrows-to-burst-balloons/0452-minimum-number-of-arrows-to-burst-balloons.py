class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        if not points:
            return 0
            
        # Sort the balloons by their end coordinate
        points.sort(key=lambda x: x[1])
        
        arrows = 1
        # Position of the first arrow (at the end of the first balloon)
        arrow_pos = points[0][1]
        
        for start, end in points[1:]:
            # If the current balloon starts after the last arrow's position, 
            # it is not burst, so we need a new arrow
            if start > arrow_pos:
                arrows += 1
                arrow_pos = end
                
        return arrows