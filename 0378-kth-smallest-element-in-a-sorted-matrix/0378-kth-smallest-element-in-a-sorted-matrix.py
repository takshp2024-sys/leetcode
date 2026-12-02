class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        n = len(matrix)
        low = matrix[0][0]
        high = matrix[n - 1][n - 1]
        
        def count_less_equal(mid: int) -> int:
            # Start from the bottom-left corner
            row = n - 1
            col = 0
            count = 0
            
            while row >= 0 and col < n:
                if matrix[row][col] <= mid:
                    # All elements above in this column are also <= mid
                    count += (row + 1)
                    col += 1
                else:
                    # Current element is too large, move up
                    row -= 1
                    
            return count
            
        # Binary search for the kth smallest value
        while low < high:
            mid = low + (high - low) // 2
            
            if count_less_equal(mid) < k:
                low = mid + 1
            else:
                high = mid
                
        return low