class Solution:
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:
        len1, len2 = len(s1), len(s2)
        
        # seen[idx2] stores (idx1_count, s2_match_count) when idx2 was last seen
        seen = [None] * len2
        idx1 = 0
        idx2 = 0
        count1 = 0
        count2 = 0
        
        while count1 < n1:
            # Iterate through s1
            if s1[idx1] == s2[idx2]:
                idx2 += 1
                # If we completed a full s2
                if idx2 == len2:
                    idx2 = 0
                    count2 += 1
                    
            idx1 += 1
            # If we completed a full s1
            if idx1 == len1:
                idx1 = 0
                count1 += 1
                
                # Check for a cycle
                if seen[idx2] is not None:
                    prev_count1, prev_count2 = seen[idx2]
                    # Calculate how many s1s and s2s are in one cycle
                    cycle_len1 = count1 - prev_count1
                    cycle_len2 = count2 - prev_count2
                    
                    # Calculate how many times we can repeat this cycle
                    remaining_cycles = (n1 - count1) // cycle_len1
                    
                    # Fast forward
                    count1 += remaining_cycles * cycle_len1
                    count2 += remaining_cycles * cycle_len2
                else:
                    # Record the state
                    seen[idx2] = (count1, count2)
                    
        # We found count2 copies of s2. We need m such that [s2, m] is obtained.
        # So m = count2 // n2
        return count2 // n2