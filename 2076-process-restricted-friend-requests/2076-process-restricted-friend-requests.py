class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        # DSU initialization
        parent = list(range(n))
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
            
        def union(x, y):
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                parent[rootY] = rootX
                
        # Pre-process restrictions: for each person, store the list of restricted people
        # We can also just keep the restriction list and check for each request
        # Since n <= 1000, we can check all restrictions for a request.
        
        result = []
        
        for u, v in requests:
            root_u = find(u)
            root_v = find(v)
            
            # If they are already in the same component, it's successful
            if root_u == root_v:
                result.append(True)
                continue
                
            # Check if merging their components would violate any restriction
            can_merge = True
            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)
                
                # If the restriction is between the two components we are trying to merge
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_merge = False
                    break
                    
            if can_merge:
                union(u, v)
                result.append(True)
            else:
                result.append(False)
                
        return result