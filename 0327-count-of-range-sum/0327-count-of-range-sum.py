class Solution:
    def countRangeSum(self, nums: List[int], lower: int, upper: int) -> int:
        # Compute prefix sums
        prefix = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            prefix[i + 1] = prefix[i] + nums[i]
            
        self.count = 0
        
        def merge_sort(lo, hi):
            if lo >= hi:
                return
            mid = (lo + hi) // 2
            merge_sort(lo, mid)
            merge_sort(mid + 1, hi)
            
            # Count valid pairs (i, j) where i in [lo, mid] and j in [mid+1, hi]
            # such that lower <= prefix[j] - prefix[i] <= upper
            i = lo
            j = mid + 1
            k = mid + 1
            
            # Use two pointers to find the range of valid j for each i
            while i <= mid:
                while j <= hi and prefix[j] - prefix[i] < lower:
                    j += 1
                while k <= hi and prefix[k] - prefix[i] <= upper:
                    k += 1
                self.count += (k - j)
                i += 1
                
            # Merge the two halves
            temp = []
            p1, p2 = lo, mid + 1
            while p1 <= mid and p2 <= hi:
                if prefix[p1] <= prefix[p2]:
                    temp.append(prefix[p1])
                    p1 += 1
                else:
                    temp.append(prefix[p2])
                    p2 += 1
            while p1 <= mid:
                temp.append(prefix[p1])
                p1 += 1
            while p2 <= hi:
                temp.append(prefix[p2])
                p2 += 1
                
            prefix[lo:hi + 1] = temp
            
        merge_sort(0, len(prefix) - 1)
        return self.count