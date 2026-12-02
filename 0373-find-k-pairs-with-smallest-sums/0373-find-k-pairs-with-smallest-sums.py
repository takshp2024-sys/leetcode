import heapq

class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        if not nums1 or not nums2 or k == 0:
            return []
            
        m, n = len(nums1), len(nums2)
        # Min-heap storing (sum, i, j)
        heap = []
        
        # Initialize the heap with the first element of nums2 paired with the first k elements of nums1
        for i in range(min(m, k)):
            heapq.heappush(heap, (nums1[i] + nums2[0], i, 0))
            
        result = []
        
        while heap and len(result) < k:
            sum_val, i, j = heapq.heappop(heap)
            result.append([nums1[i], nums2[j]])
            
            # If there is another element in the current row of nums2, push the next pair
            if j + 1 < n:
                heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
                
        return result