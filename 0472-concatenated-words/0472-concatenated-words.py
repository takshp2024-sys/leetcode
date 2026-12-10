class Solution:
    def findAllConcatenatedWordsInADict(self, words: List[str]) -> List[str]:
        # Sort words by length so we process shorter words first
        words.sort(key=len)
        word_set = set()
        result = []
        
        def can_form(word: str) -> bool:
            # dp[i] will be True if the prefix word[:i] can be formed by concatenating words
            dp = [False] * (len(word) + 1)
            dp[0] = True
            
            for i in range(1, len(word) + 1):
                for j in range(i):
                    # If the prefix up to j can be formed, and the substring from j to i is a valid word
                    if dp[j] and word[j:i] in word_set:
                        dp[i] = True
                        break
                        
            return dp[len(word)]
            
        for word in words:
            # If the word can be formed by at least two words in the set
            if word and can_form(word):
                result.append(word)
            # Add the current word to the set for future checks
            word_set.add(word)
            
        return result