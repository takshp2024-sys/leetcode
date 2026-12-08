class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        
        child = 0
        cookie = 0
        
        while child < len(g) and cookie < len(s):
            # If the cookie can satisfy the child, assign it
            if s[cookie] >= g[child]:
                child += 1
                
            # Move to the next cookie regardless
            cookie += 1
            
        return child