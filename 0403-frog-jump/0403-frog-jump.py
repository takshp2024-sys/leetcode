class Solution:
    def canCross(self, stones: List[int]) -> bool:
        target = stones[-1]
        stone_set = set(stones)
        memo = {}
        
        def dfs(pos: int, k: int) -> bool:
            if pos == target:
                return True
                
            if (pos, k) in memo:
                return memo[(pos, k)]
                
            for jump in (k - 1, k, k + 1):
                if jump > 0 and (pos + jump) in stone_set:
                    # The first jump must be exactly 1 unit
                    if pos == 0 and jump != 1:
                        continue
                        
                    if dfs(pos + jump, jump):
                        memo[(pos, k)] = True
                        return True
                        
            memo[(pos, k)] = False
            return False
            
        return dfs(0, 1)