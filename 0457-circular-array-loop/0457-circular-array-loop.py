class Solution:
    def circularArrayLoop(self, nums: List[int]) -> bool:
        n = len(nums)
        
        def get_next(i):
            return (i + nums[i]) % n
            
        for i in range(n):
            if nums[i] == 0:
                continue
                
            slow, fast = i, i
            
            # Move pointers while they are in the same direction
            while True:
                slow = get_next(slow)
                fast = get_next(get_next(fast))
                
                # Check if directions are consistent
                if nums[slow] * nums[i] <= 0 or nums[fast] * nums[i] <= 0 or nums[get_next(fast)] * nums[i] <= 0:
                    break
                    
                if slow == fast:
                    # Check cycle length
                    if slow == get_next(slow):
                        break
                    return True
                    
            # Mark visited nodes to avoid reprocessing
            slow = i
            while nums[slow] * nums[i] > 0:
                next_idx = get_next(slow)
                nums[slow] = 0
                slow = next_idx
                
        return False