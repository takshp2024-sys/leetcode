class Solution:
    def reverseVowels(self, s: str) -> str:
        # Convert string to list since strings are immutable in Python
        s_list = list(s)
        vowels = set('aeiouAEIOU')
        
        left, right = 0, len(s_list) - 1
        
        while left < right:
            # Move left pointer until it points to a vowel
            while left < right and s_list[left] not in vowels:
                left += 1
            # Move right pointer until it points to a vowel
            while left < right and s_list[right] not in vowels:
                right -= 1
                
            # If both point to vowels, swap them
            if left < right:
                s_list[left], s_list[right] = s_list[right], s_list[left]
                left += 1
                right -= 1
                
        # Convert list back to string
        return "".join(s_list)