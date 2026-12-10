import bisect

class Solution:
    def findRadius(self, houses: List[int], heaters: List[int]) -> int:
        houses.sort()
        heaters.sort()
        
        def can_cover(radius):
            for house in houses:
                # Find the insertion point of the house in the sorted heaters array
                idx = bisect.bisect_left(heaters, house)
                
                # Check the heater to the right (if it exists)
                dist_right = heaters[idx] - house if idx < len(heaters) else float('inf')
                
                # Check the heater to the left (if it exists)
                dist_left = house - heaters[idx - 1] if idx > 0 else float('inf')
                
                # If the closest heater is further than the radius, this radius is not enough
                if min(dist_left, dist_right) > radius:
                    return False
                    
            return True
            
        # Binary search for the minimum radius
        left, right = 0, max(houses[-1] - heaters[0], heaters[-1] - houses[0])
        
        while left < right:
            mid = (left + right) // 2
            if can_cover(mid):
                right = mid
            else:
                left = mid + 1
                
        return left