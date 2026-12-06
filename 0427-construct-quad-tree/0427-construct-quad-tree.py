"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def build(r0, r1, c0, c1):
            # Check if all values in the current sub-grid are the same
            val = grid[r0][c0]
            is_same = True
            
            for r in range(r0, r1):
                for c in range(c0, c1):
                    if grid[r][c] != val:
                        is_same = False
                        break
                if not is_same:
                    break
                    
            # If all values are the same, it's a leaf node
            if is_same:
                return Node(val == 1, True, None, None, None, None)
                
            # Otherwise, split into four quadrants
            mid_r = (r0 + r1) // 2
            mid_c = (c0 + c1) // 2
            
            topLeft = build(r0, mid_r, c0, mid_c)
            topRight = build(r0, mid_r, mid_c, c1)
            bottomLeft = build(mid_r, r1, c0, mid_c)
            bottomRight = build(mid_r, r1, mid_c, c1)
            
            # Return an internal node with the four children
            return Node(False, False, topLeft, topRight, bottomLeft, bottomRight)
            
        return build(0, len(grid), 0, len(grid[0]))