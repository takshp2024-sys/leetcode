class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)
        
        # Check missing character types
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        missing_types = (not has_lower) + (not has_upper) + (not has_digit)
        
        # Find all repeating sequences of length >= 3
        replacements = 0
        one_seq = 0  # count of sequences with L % 3 == 0
        two_seq = 0  # count of sequences with L % 3 == 1
        
        i = 0
        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            
            length = j - i
            if length >= 3:
                replacements += length // 3
                if length % 3 == 0:
                    one_seq += 1
                elif length % 3 == 1:
                    two_seq += 1
            i = j
            
        # Case 1: Length < 6
        if n < 6:
            return max(6 - n, missing_types)
            
        # Case 2: Length between 6 and 20
        elif n <= 20:
            return max(missing_types, replacements)
            
        # Case 3: Length > 20
        else:
            deletions = n - 20
            
            # Use deletions to reduce replacements
            # First, handle sequences with L % 3 == 0 (cost 1 deletion to reduce 1 replacement)
            if deletions >= one_seq:
                deletions -= one_seq
                replacements -= one_seq
            else:
                replacements -= deletions
                deletions = 0
                
            # Next, handle sequences with L % 3 == 1 (cost 2 deletions to reduce 1 replacement)
            if deletions > 0 and two_seq > 0:
                # Each 2 deletions reduce 1 replacement
                can_reduce = min(two_seq, deletions // 2)
                replacements -= can_reduce
                deletions -= can_reduce * 2
                
            # Finally, use any remaining deletions (cost 3 deletions to reduce 1 replacement)
            if deletions > 0:
                replacements -= deletions // 3
                replacements = max(0, replacements)
                
            # Total steps = deletions + max(missing_types, remaining_replacements)
            return (n - 20) + max(missing_types, replacements)