class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        
        def count_steps(curr: int, n: int) -> int:
            """Counts the number of nodes in the subtree rooted at curr, up to n."""
            steps = 0
            first = curr
            last = curr
            
            while first <= n:
                # Add the number of nodes at the current level
                steps += min(n, last) - first + 1
                # Move to the next level
                first *= 10
                last = last * 10 + 9
                
            return steps
            
        curr = 1
        k -= 1  # Since we start at 1, we have already found the 1st number
        
        while k > 0:
            steps = count_steps(curr, n)
            
            if steps <= k:
                # The k-th number is not in this subtree, move to the next sibling
                k -= steps
                curr += 1
            else:
                # The k-th number is in this subtree, move down to the first child
                curr *= 10
                k -= 1
                
        return curr