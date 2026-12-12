class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def merge_sort(lo: int, hi: int) -> int:
            if hi - lo <= 1:
                return 0

            mid = (lo + hi) // 2
            count = merge_sort(lo, mid) + merge_sort(mid, hi)

            # Count reverse pairs across sorted halves [lo, mid) and [mid, hi)
            r = mid
            for i in range(lo, mid):
                while r < hi and nums[i] > 2 * nums[r]:
                    r += 1
                count += r - mid

            # Standard merge of two sorted slices
            merged: list[int] = []
            left_ptr, right_ptr = lo, mid
            while left_ptr < mid and right_ptr < hi:
                if nums[left_ptr] <= nums[right_ptr]:
                    merged.append(nums[left_ptr])
                    left_ptr += 1
                else:
                    merged.append(nums[right_ptr])
                    right_ptr += 1

            merged.extend(nums[left_ptr:mid])
            merged.extend(nums[right_ptr:hi])
            nums[lo:hi] = merged

            return count

        return merge_sort(0, len(nums))