from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # Build the graph
        graph = defaultdict(list)
        for (u, v), val in zip(equations, values):
            graph[u].append((v, val))
            graph[v].append((u, 1.0 / val))
            
        def bfs(start, end):
            # If either variable is not in the graph, return -1.0
            if start not in graph or end not in graph:
                return -1.0
                
            # If they are the same variable, the result is 1.0
            if start == end:
                return 1.0
                
            queue = deque([(start, 1.0)])
            visited = set([start])
            
            while queue:
                current, current_product = queue.popleft()
                
                if current == end:
                    return current_product
                    
                for neighbor, weight in graph[current]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, current_product * weight))
                        
            return -1.0
            
        return [bfs(c, d) for c, d in queries]