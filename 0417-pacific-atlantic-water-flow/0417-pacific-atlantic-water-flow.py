class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
            
        m, n = len(heights), len(heights[0])
        pacific_reachable = set()
        atlantic_reachable = set()
        
        def dfs(r, c, visited):
            visited.add((r, c))
            # Check all 4 directions
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc
                # If the neighbor is within bounds, not visited, and its height is >= current
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited:
                    if heights[nr][nc] >= heights[r][c]:
                        dfs(nr, nc, visited)
                        
        # Start DFS from Pacific Ocean borders (top row, left col)
        for i in range(m):
            dfs(i, 0, pacific_reachable)       # Left column
            dfs(i, n - 1, atlantic_reachable)   # Right column
            
        for j in range(n):
            dfs(0, j, pacific_reachable)       # Top row
            dfs(m - 1, j, atlantic_reachable)   # Bottom row
            
        # Find the intersection of both reachable sets
        result = []
        for r in range(m):
            for c in range(n):
                if (r, c) in pacific_reachable and (r, c) in atlantic_reachable:
                    result.append([r, c])
                    
        return result