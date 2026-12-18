class Solution:
    def singleNonDuplicate(self, nums: list[int]) -> int:
        lo, hi = 0, len(nums) - 1

        while lo < hi:
            mid = lo + (hi - lo) // 2
            if mid % 2 == 1:
                mid -= 1  # snap to the start of the pair

            if nums[mid] == nums[mid + 1]:
                lo = mid + 2  # single element is strictly to the right
            else:
                hi = mid      # single element is at mid or to the left

        return nums[lo]