class Solution:
    def largestPalindrome(self, n: int) -> int:
        if n == 1:
            return 9
            
        # Maximum n-digit number
        upper = 10**n - 1
        # Lower bound for n-digit number
        lower = 10**(n - 1)
        
        # We start searching for the palindrome from the upper bound
        # The first half of the palindrome will be around the square root of the max product
        # We iterate backwards from 'upper'
        for half in range(upper, lower - 1, -1):
            # Construct the palindrome by mirroring the 'half'
            # e.g., if half = 99, palindrome = 9999
            # if half = 98, palindrome = 9889
            s = str(half)
            palindrome = int(s + s[::-1])
            
            # Check if this palindrome can be factored into two n-digit numbers
            # We only need to check factors from 'upper' down to 'lower'
            i = upper
            while i * i >= palindrome and i >= lower:
                if palindrome % i == 0:
                    quotient = palindrome // i
                    # Check if the quotient is also an n-digit number
                    if quotient >= lower and quotient <= upper:
                        return palindrome % 1337
                i -= 1
                
        return -1