from collections import deque

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        # Convert bank to a set for O(1) lookups
        bank_set = set(bank)
        
        # If the endGene is not in the bank, it's impossible to reach
        if endGene not in bank_set:
            return -1
            
        # Queue for BFS: stores tuples of (current_gene, mutations)
        queue = deque([(startGene, 0)])
        visited = set([startGene])
        
        while queue:
            current_gene, mutations = queue.popleft()
            
            # If we've reached the target, return the number of mutations
            if current_gene == endGene:
                return mutations
                
            # Try changing each character to 'A', 'C', 'G', or 'T'
            for i in range(len(current_gene)):
                for char in "ACGT":
                    # Skip if it's the same character
                    if current_gene[i] == char:
                        continue
                        
                    # Create the mutated gene
                    next_gene = current_gene[:i] + char + current_gene[i+1:]
                    
                    # If the mutation is valid and hasn't been visited
                    if next_gene in bank_set and next_gene not in visited:
                        visited.add(next_gene)
                        queue.append((next_gene, mutations + 1))
                        
        # If the queue is exhausted without reaching endGene, return -1
        return -1