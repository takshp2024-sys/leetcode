class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        n = len(score)
        # Create a list of (score, original_index) and sort by score descending
        sorted_scores = sorted([(s, i) for i, s in enumerate(score)], reverse=True)
        
        result = [""] * n
        
        for rank, (_, idx) in enumerate(sorted_scores, 1):
            if rank == 1:
                result[idx] = "Gold Medal"
            elif rank == 2:
                result[idx] = "Silver Medal"
            elif rank == 3:
                result[idx] = "Bronze Medal"
            else:
                result[idx] = str(rank)
                
        return result