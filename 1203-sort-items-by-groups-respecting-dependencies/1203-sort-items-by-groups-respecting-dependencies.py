from collections import deque, defaultdict

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Assign unique group IDs to items with no group (-1)
        # We use a new group ID starting from m for each ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
                
        # Build the graph and in-degrees for items
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        
        # Build the graph and in-degrees for groups
        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m
        
        for i in range(n):
            for prev in beforeItems[i]:
                # Add edge prev -> i in the item graph
                item_graph[prev].append(i)
                item_indegree[i] += 1
                
                # If they belong to different groups, add an edge between the groups
                if group[i] != group[prev]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1
                    
        # Helper function for topological sort
        def topo_sort(graph, indegree):
            queue = deque([i for i in range(len(graph)) if indegree[i] == 0])
            result = []
            
            while queue:
                node = queue.popleft()
                result.append(node)
                
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
                        
            # If we couldn't process all nodes, there's a cycle
            return result if len(result) == len(graph) else []
            
        # Topologically sort the items and the groups
        sorted_items = topo_sort(item_graph, item_indegree)
        sorted_groups = topo_sort(group_graph, group_indegree)
        
        # If either sort fails, return an empty list
        if not sorted_items or not sorted_groups:
            return []
            
        # Group the sorted items by their group ID
        group_to_items = defaultdict(list)
        for item in sorted_items:
            group_to_items[group[item]].append(item)
            
        # Construct the final result by placing items group by group
        result = []
        for g in sorted_groups:
            result.extend(group_to_items[g])
            
        return result