class Solution:
    def countBits(self, n: int) -> List[int]:
        # Initialize an array of size n + 1 with zeros
        ans = [0] * (n + 1)
        
        for i in range(1, n + 1):
            # ans[i >> 1] is the count for i // 2 (which we've already computed)
            # (i & 1) is 1 if i is odd, 0 if i is even
            ans[i] = ans[i >> 1] + (i & 1)
            
        return ans