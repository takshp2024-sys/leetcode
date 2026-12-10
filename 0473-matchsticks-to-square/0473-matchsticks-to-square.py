class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total_sum = sum(matchsticks)
        
        # If the total sum is not divisible by 4, it's impossible
        if total_sum % 4 != 0:
            return False
            
        target = total_sum // 4
        
        # If the largest stick is longer than the side length, it's impossible
        if max(matchsticks) > target:
            return False
            
        # Sort in descending order to prune the search tree faster
        matchsticks.sort(reverse=True)
        
        # sides array to keep track of the sum of each of the 4 sides
        sides = [0] * 4
        
        def dfs(index):
            # If all matchsticks are placed, we have a valid square
            if index == len(matchsticks):
                return True
                
            # Try placing the current matchstick into each of the 4 sides
            for i in range(4):
                # If adding the stick exceeds the target, skip
                if sides[i] + matchsticks[index] > target:
                    continue
                    
                # Optimization: If two sides have the same length, only try one of them
                # (Placing the stick in either side will lead to the same result)
                if i > 0 and sides[i] == sides[i - 1]:
                    continue
                    
                # Place the stick
                sides[i] += matchsticks[index]
                
                # Recurse to place the next stick
                if dfs(index + 1):
                    return True
                    
                # Backtrack: remove the stick
                sides[i] -= matchsticks[index]
                
            return False
            
        return dfs(0)