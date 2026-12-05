import heapq

class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        if not heightMap or not heightMap[0]:
            return 0
            
        m, n = len(heightMap), len(heightMap[0])
        # If the grid is too small to trap water, return 0
        if m < 3 or n < 3:
            return 0
            
        visited = [[False] * n for _ in range(m)]
        heap = []
        
        # Add all boundary cells to the heap
        for i in range(m):
            for j in range(n):
                if i == 0 or i == m - 1 or j == 0 or j == n - 1:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited[i][j] = True
                    
        total_water = 0
        # Directions for neighbors (up, down, left, right)
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        while heap:
            height, r, c = heapq.heappop(heap)
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                # Check bounds and if the neighbor has been visited
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    
                    # If the neighbor is lower than the current boundary, it traps water
                    if heightMap[nr][nc] < height:
                        total_water += height - heightMap[nr][nc]
                        
                    # Push the neighbor with the updated boundary height
                    heapq.heappush(heap, (max(height, heightMap[nr][nc]), nr, nc))
                    
        return total_water