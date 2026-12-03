class Solution:
    def lexicalOrder(self, n: int) -> List[int]:
        result = []
        curr = 1
        
        for _ in range(n):
            result.append(curr)
            
            # Try to go to the next level (append a '0' to the right)
            if curr * 10 <= n:
                curr *= 10
            else:
                # If we can't go deeper, move to the next sibling
                # If we reach the end of a level (e.g., curr == n or curr % 10 == 9), backtrack
                while curr % 10 == 9 or curr + 1 > n:
                    curr //= 10
                curr += 1
                
        return result