class Solution:
    def validUtf8(self, data: List[int]) -> bool:
        i = 0
        n = len(data)
        
        while i < n:
            # Get the least significant 8 bits of the current byte
            byte = data[i] & 0xFF
            
            # Determine the number of continuation bytes needed
            if (byte >> 7) == 0b0:
                # 1-byte character
                expected_continuations = 0
            elif (byte >> 5) == 0b110:
                # 2-byte character
                expected_continuations = 1
            elif (byte >> 4) == 0b1110:
                # 3-byte character
                expected_continuations = 2
            elif (byte >> 3) == 0b11110:
                # 4-byte character
                expected_continuations = 3
            else:
                return False
                
            # Check if we have enough bytes left
            if i + expected_continuations >= n:
                return False
                
            # Verify all continuation bytes start with '10'
            for j in range(1, expected_continuations + 1):
                if (data[i + j] >> 6) != 0b10:
                    return False
                    
            # Move to the next character
            i += expected_continuations + 1
            
        return True