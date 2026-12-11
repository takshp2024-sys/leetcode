from sortedcontainers import SortedList

class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        result = []
        window = SortedList()
        
        for i in range(len(nums)):
            # Add the new element to the window
            window.add(nums[i])
            
            # If the window size exceeds k, remove the oldest element
            if i >= k:
                window.remove(nums[i - k])
                
            # Once we have exactly k elements, calculate the median
            if i >= k - 1:
                if k % 2 == 1:
                    # Odd window size: median is the middle element
                    result.append(float(window[k // 2]))
                else:
                    # Even window size: median is the average of the two middle elements
                    median = (window[k // 2 - 1] + window[k // 2]) / 2.0
                    result.append(median)
                    
        return result