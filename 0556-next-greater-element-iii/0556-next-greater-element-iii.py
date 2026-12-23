class Solution:
    def nextGreaterElement(self, n: int) -> int:
        digits = list(str(n))
        m = len(digits)

        # 1. Find rightmost ascent (pivot)
        pivot = -1
        for i in range(m - 2, -1, -1):
            if digits[i] < digits[i + 1]:
                pivot = i
                break

        if pivot == -1:
            return -1

        # 2. Swap pivot with the rightmost digit strictly greater than digits[pivot]
        for j in range(m - 1, pivot, -1):
            if digits[j] > digits[pivot]:
                digits[pivot], digits[j] = digits[j], digits[pivot]
                break

        # 3. Reverse the suffix to minimize the trailing value
        digits[pivot + 1 :] = reversed(digits[pivot + 1 :])

        result = int("".join(digits))
        return result if result <= 2**31 - 1 else -1