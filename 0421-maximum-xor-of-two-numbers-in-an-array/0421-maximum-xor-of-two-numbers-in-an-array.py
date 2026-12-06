class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        max_xor = 0
        mask = 0
        
        # We have 31 bits to consider for a 32-bit signed integer (from bit 30 down to 0)
        for i in range(30, -1, -1):
            # Update the mask to include the current bit
            mask |= (1 << i)
            
            # Store the prefixes of all numbers
            prefixes = set()
            for num in nums:
                prefixes.add(num & mask)
                
            # Hypothesize that the current bit of the max XOR is 1
            target = max_xor | (1 << i)
            
            # Check if there exists a pair of prefixes that can XOR to 'target'
            for prefix in prefixes:
                if (prefix ^ target) in prefixes:
                    # If found, update max_xor and break out of the inner loop
                    max_xor = target
                    break
                    
        return max_xor