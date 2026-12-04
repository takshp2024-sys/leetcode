class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        result = []
        
        # Iterate through all possible hours (0 to 11)
        for h in range(12):
            # Iterate through all possible minutes (0 to 59)
            for m in range(60):
                # Count the total set bits in hours and minutes
                if bin(h).count('1') + bin(m).count('1') == turnedOn:
                    # Format the time: hour without leading zero, minute with leading zero
                    result.append(f"{h}:{m:02d}")
                    
        return result