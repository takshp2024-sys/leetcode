class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        perimeter = 0
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    # Each land cell starts with a perimeter contribution of 4
                    perimeter += 4
                    
                    # Check the cell above (if it's land, subtract 2 for the shared edge)
                    if r > 0 and grid[r - 1][c] == 1:
                        perimeter -= 2
                        
                    # Check the cell to the left (if it's land, subtract 2 for the shared edge)
                    if c > 0 and grid[r][c - 1] == 1:
                        perimeter -= 2
                        
        return perimeter