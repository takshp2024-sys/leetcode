from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        BOUND = 10**5

        # Top 3 largest values
        max1 = max2 = max3 = float("-inf")
        # Top 2 smallest values
        min1 = min2 = float("inf")

        for x in nums:
            if x >= max1:
                max3, max2, max1 = max2, max1, x
            elif x >= max2:
                max3, max2 = max2, x
            elif x > max3:
                max3 = x

            if x <= min1:
                min2, min1 = min1, x
            elif x < min2:
                min2 = x

        # Best product of 2 distinct elements * BOUND (when product of the 2 is positive)
        best_pair_pos = max(max1 * max2, min1 * min2)
        cand_pos = BOUND * best_pair_pos

        # Best product of 2 distinct elements * (-BOUND) (when product of the 2 is negative)
        cand_neg = -BOUND * (min1 * max1)

        # Best product of 3 elements without relying on the replaced slot
        no_replace = max(max1 * max2 * max3, min1 * min2 * max1)

        return int(max(cand_pos, cand_neg, no_replace))