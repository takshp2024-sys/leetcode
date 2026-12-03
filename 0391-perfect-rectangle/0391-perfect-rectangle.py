class Solution:
    def isRectangleCover(self, rectangles: List[List[int]]) -> bool:
        # Track the total area and the bounding box coordinates
        total_area = 0
        min_x = float('inf')
        min_y = float('inf')
        max_x = float('-inf')
        max_y = float('-inf')
        
        # Set to store the corners
        corners = set()
        
        for x1, y1, x2, y2 in rectangles:
            # Add the rectangle's area
            total_area += (x2 - x1) * (y2 - y1)
            
            # Update bounding box
            min_x = min(min_x, x1)
            min_y = min(min_y, y1)
            max_x = max(max_x, x2)
            max_y = max(max_y, y2)
            
            # Toggle the corners in the set
            for point in [(x1, y1), (x1, y2), (x2, y1), (x2, y2)]:
                if point in corners:
                    corners.remove(point)
                else:
                    corners.add(point)
                    
        # Check if the total area matches the bounding box area
        if total_area != (max_x - min_x) * (max_y - min_y):
            return False
            
        # Check if the remaining corners are exactly the 4 corners of the bounding box
        expected_corners = {(min_x, min_y), (min_x, max_y), (max_x, min_y), (max_x, max_y)}
        
        return corners == expected_corners