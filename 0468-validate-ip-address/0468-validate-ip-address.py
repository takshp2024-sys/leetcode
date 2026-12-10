class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        if "." in queryIP:
            return self.validateIPv4(queryIP)
        elif ":" in queryIP:
            return self.validateIPv6(queryIP)
        else:
            return "Neither"
            
    def validateIPv4(self, IP: str) -> str:
        parts = IP.split(".")
        if len(parts) != 4:
            return "Neither"
            
        for part in parts:
            # Check if part is empty or has leading zeros (e.g., "01" or "00")
            if not part or (len(part) > 1 and part[0] == '0'):
                return "Neither"
            # Check if part contains only digits
            if not part.isdigit():
                return "Neither"
            # Check if part is within the valid range [0, 255]
            if int(part) > 255:
                return "Neither"
                
        return "IPv4"
        
    def validateIPv6(self, IP: str) -> str:
        parts = IP.split(":")
        if len(parts) != 8:
            return "Neither"
            
        hex_digits = set("0123456789abcdefABCDEF")
        for part in parts:
            # Check if part is empty or has length greater than 4
            if not part or len(part) > 4:
                return "Neither"
            # Check if part contains only valid hexadecimal characters
            for char in part:
                if char not in hex_digits:
                    return "Neither"
                    
        return "IPv6"