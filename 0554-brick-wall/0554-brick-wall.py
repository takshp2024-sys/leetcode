from collections import defaultdict


class Solution:
    def leastBricks(self, wall: list[list[int]]) -> int:
        edge_count: dict[int, int] = defaultdict(int)
        max_edges = 0

        for row in wall:
            pos = 0
            for brick in row[:-1]:  # Exclude the right outer wall edge
                pos += brick
                edge_count[pos] += 1
                if edge_count[pos] > max_edges:
                    max_edges = edge_count[pos]

        return len(wall) - max_edges