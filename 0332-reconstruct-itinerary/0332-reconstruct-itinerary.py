from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # Build the graph: from_airport -> list of to_airports
        graph = defaultdict(list)
        for src, dst in tickets:
            graph[src].append(dst)
            
        # Sort the destinations in reverse order so we can pop from the end
        # This ensures we always pick the lexicographically smallest destination
        for src in graph:
            graph[src].sort(reverse=True)
            
        itinerary = []
        
        def dfs(airport):
            # While there are outgoing tickets from the current airport
            while graph[airport]:
                # Pop the smallest destination
                next_dest = graph[airport].pop()
                dfs(next_dest)
                
            # Once all outgoing edges are exhausted, add the airport to the itinerary
            itinerary.append(airport)
            
        # Start DFS from JFK
        dfs("JFK")
        
        # The itinerary is built in reverse order (post-order), so reverse it
        return itinerary[::-1]