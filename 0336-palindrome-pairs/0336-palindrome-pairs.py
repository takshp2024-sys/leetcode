class Solution:
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        # Map each word to its index
        word_map = {word: i for i, word in enumerate(words)}
        result = []
        
        for i, word in enumerate(words):
            n = len(word)
            for j in range(n + 1):
                # Split the word into prefix and suffix
                prefix = word[:j]
                suffix = word[j:]
                
                # Case 1: If prefix is palindrome, check if reversed suffix exists
                # e.g., word = "lls", j = 1: prefix = "l" (palindrome), suffix = "ls"
                # reversed suffix = "sl". If "sl" exists, "sl" + "lls" is a palindrome.
                if prefix == prefix[::-1]:
                    reversed_suffix = suffix[::-1]
                    if reversed_suffix in word_map and word_map[reversed_suffix] != i:
                        result.append([word_map[reversed_suffix], i])
                        
                # Case 2: If suffix is palindrome, check if reversed prefix exists
                # We use j < n to avoid duplicate checking (j = n is the full word as prefix)
                # e.g., word = "sssll", j = 3: prefix = "sss", suffix = "ll" (palindrome)
                # reversed prefix = "sss". If "sss" exists, "sssll" + "sss" is a palindrome.
                if j < n and suffix == suffix[::-1]:
                    reversed_prefix = prefix[::-1]
                    if reversed_prefix in word_map and word_map[reversed_prefix] != i:
                        result.append([i, word_map[reversed_prefix]])
                        
        return result