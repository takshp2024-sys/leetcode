class Solution:
    def numberOfBoomerangs(self, points: List[List[int]]) -> int:
        total_boomerangs = 0
        
        for i in range(len(points)):
            # Dictionary to count the frequency of each distance from point i
            distance_counts = {}
            
            for j in range(len(points)):
                if i != j:
                    # Calculate the squared distance to avoid floating point issues
                    dx = points[i][0] - points[j][0]
                    dy = points[i][1] - points[j][1]
                    dist_sq = dx * dx + dy * dy
                    
                    distance_counts[dist_sq] = distance_counts.get(dist_sq, 0) + 1
                    
            # For each distance, if there are 'count' points, they form count * (count - 1) boomerangs
            for count in distance_counts.values():
                total_boomerangs += count * (count - 1)
                
        return total_boomerangs