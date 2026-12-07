class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0
        
        while i < n:
            if hamsters[i] == 'H':
                # Try to place a bucket to the right
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Skip the next two positions since this bucket feeds current and next hamster
                    i += 3
                    continue
                # Try to place a bucket to the left
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                else:
                    # Cannot feed this hamster
                    return -1
            else:
                i += 1
                
        return buckets