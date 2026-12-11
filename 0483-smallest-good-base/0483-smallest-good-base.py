class Solution:
    def smallestGoodBase(self, n: str) -> str:
        num = int(n)
        
        # The maximum length of the sequence of 1s is when the base is 2.
        # For n <= 10^18, the max length is around 60.
        # We iterate m (the number of digits) from largest to smallest to find the smallest base.
        for m in range(60, 1, -1):
            # Binary search for the base k
            left, right = 2, num - 1
            
            while left <= right:
                mid = left + (right - left) // 2
                
                # Calculate the sum of the geometric series: 1 + mid + mid^2 + ... + mid^(m-1)
                # We use a helper function to prevent overflow and handle large powers
                total = 1
                for _ in range(m - 1):
                    total = total * mid + 1
                    if total > num:
                        break
                        
                if total == num:
                    return str(mid)
                elif total < num:
                    left = mid + 1
                else:
                    right = mid - 1
                    
        # The fallback for m=2 is always valid: n = 1 + (n - 1)
        return str(num - 1)