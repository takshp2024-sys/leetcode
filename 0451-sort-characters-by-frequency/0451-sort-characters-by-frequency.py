from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        # Step 1: Count the frequency of each character
        counts = Counter(s)
        
        # Step 2: Create buckets where index = frequency
        # The maximum possible frequency is len(s)
        buckets = [[] for _ in range(len(s) + 1)]
        for char, freq in counts.items():
            buckets[freq].append(char)
            
        # Step 3: Build the result string from highest frequency to lowest
        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for char in buckets[freq]:
                result.append(char * freq)
                
        return "".join(result)