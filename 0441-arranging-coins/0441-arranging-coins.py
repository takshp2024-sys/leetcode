class Solution:
    def arrangeCoins(self, n: int) -> int:
        left, right = 1, n
        
        while left <= right:
            mid = left + (right - left) // 2
            # Calculate the total coins needed for 'mid' rows
            coins_needed = mid * (mid + 1) // 2
            
            if coins_needed == n:
                return mid
            elif coins_needed < n:
                left = mid + 1
            else:
                right = mid - 1
                
        # When the loop ends, 'right' will be the largest k such that k*(k+1)/2 <= n
        return right