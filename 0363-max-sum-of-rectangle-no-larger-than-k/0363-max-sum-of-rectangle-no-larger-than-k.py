import bisect

class Solution:
    def maxSumSubmatrix(self, matrix: List[List[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        
        # Ensure we iterate over the smaller dimension for the outer loops
        # If rows are more than columns, we can transpose the matrix to optimize
        if m > n:
            matrix = [list(row) for row in zip(*matrix)]
            m, n = n, m
            
        max_sum = float('-inf')
        
        # Iterate over all pairs of top and bottom rows
        for top in range(m):
            # Initialize a 1D array to store the sum of columns between 'top' and 'bottom'
            col_sums = [0] * n
            for bottom in range(top, m):
                # Update the column sums
                for c in range(n):
                    col_sums[c] += matrix[bottom][c]
                    
                # Now we have a 1D array 'col_sums'. We need to find the max subarray sum <= k
                # We use prefix sums and a sorted list to find the best previous prefix sum
                prefix_sums = [0]
                current_sum = 0
                
                for val in col_sums:
                    current_sum += val
                    
                    # We want current_sum - previous_sum <= k
                    # => previous_sum >= current_sum - k
                    # We find the smallest previous_sum that is >= current_sum - k
                    target = current_sum - k
                    idx = bisect.bisect_left(prefix_sums, target)
                    
                    if idx < len(prefix_sums):
                        # The max valid subarray sum is current_sum - prefix_sums[idx]
                        max_sum = max(max_sum, current_sum - prefix_sums[idx])
                        
                    # Insert the current prefix sum into the sorted list
                    bisect.insort(prefix_sums, current_sum)
                    
        return max_sum