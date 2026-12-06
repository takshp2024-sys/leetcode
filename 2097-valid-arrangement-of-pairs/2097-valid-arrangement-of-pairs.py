import sys
from collections import defaultdict

sys.setrecursionlimit(300000)

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        # Build the graph and track in/out degrees
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)
        
        for u, v in pairs:
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1
            
        # Find the start node
        start_node = pairs[0][0]
        for node in graph:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break
                
        result = []
        
        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                dfs(next_node)
                # Add the edge to the result in post-order
                result.append([node, next_node])
                
        dfs(start_node)
        
        # The result is built in reverse order
        return result[::-1]