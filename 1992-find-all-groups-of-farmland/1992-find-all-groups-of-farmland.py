class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        result = []
        
        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    # Found top-left of a new group
                    r2, c2 = r, c
                    
                    # Find the bottom-right corner by moving right and down
                    while r2 + 1 < m and land[r2 + 1][c] == 1:
                        r2 += 1
                    while c2 + 1 < n and land[r][c2 + 1] == 1:
                        c2 += 1
                        
                    # Add to result
                    result.append([r, c, r2, c2])
                    
                    # Mark the entire rectangle as visited by setting to 0
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0
                            
        return result