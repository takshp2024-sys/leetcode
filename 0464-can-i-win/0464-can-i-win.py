class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        # If the total sum of all available numbers is less than desiredTotal,
        # no one can win, so return False.
        if (maxChoosableInteger * (maxChoosableInteger + 1)) // 2 < desiredTotal:
            return False
            
        memo = {}
        
        def dfs(mask, current_total):
            if mask in memo:
                return memo[mask]
                
            for i in range(1, maxChoosableInteger + 1):
                # Check if the number 'i' is available (bit is 0)
                bit = 1 << i
                if not (mask & bit):
                    # If picking 'i' reaches the target, current player wins
                    if current_total + i >= desiredTotal:
                        memo[mask] = True
                        return True
                        
                    # If picking 'i' leads to a state where the opponent loses, current player wins
                    if not dfs(mask | bit, current_total + i):
                        memo[mask] = True
                        return True
                        
            # If no move leads to a win, current player loses
            memo[mask] = False
            return False
            
        return dfs(0, 0)