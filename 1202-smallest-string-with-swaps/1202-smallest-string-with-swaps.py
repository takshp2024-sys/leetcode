class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        # Find with path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
            
        # Union operation
        def union(x, y):
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:
                parent[rootY] = rootX
                
        # Group indices into connected components
        for u, v in pairs:
            union(u, v)
            
        # For each component, collect the indices and characters
        groups = {}
        for i in range(n):
            root = find(i)
            if root not in groups:
                groups[root] = {'indices': [], 'chars': []}
            groups[root]['indices'].append(i)
            groups[root]['chars'].append(s[i])
            
        # Build the result string
        result = [''] * n
        for root, data in groups.items():
            indices = data['indices']
            chars = data['chars']
            
            # Sort the characters and indices
            indices.sort()
            chars.sort()
            
            # Place the sorted characters back to the sorted indices
            for i, char in zip(indices, chars):
                result[i] = char
                
        return "".join(result)