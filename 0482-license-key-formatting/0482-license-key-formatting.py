class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        # Remove dashes and convert to uppercase
        clean_s = s.replace("-", "").upper()
        
        # If the string is empty after removing dashes, return an empty string
        if not clean_s:
            return ""
            
        # Calculate the length of the first group
        first_group_len = len(clean_s) % k
        if first_group_len == 0:
            first_group_len = k
            
        result = [clean_s[:first_group_len]]
        
        # Iterate through the remaining characters in chunks of size k
        for i in range(first_group_len, len(clean_s), k):
            result.append(clean_s[i:i+k])
            
        # Join the groups with a dash
        return "-".join(result)