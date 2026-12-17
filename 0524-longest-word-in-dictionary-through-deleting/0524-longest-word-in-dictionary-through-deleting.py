class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        def is_subsequence(word: str, target: str) -> bool:
            i = j = 0
            while i < len(word) and j < len(target):
                if word[i] == target[j]:
                    i += 1
                j += 1
            return i == len(word)

        best = ""
        for word in dictionary:
            if not is_subsequence(word, s):
                continue
            if not best or (-len(word), word) < (-len(best), best):
                best = word

        return best