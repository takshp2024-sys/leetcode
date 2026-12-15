from functools import lru_cache

class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        n = len(ring)
        m = len(key)
        
        # Precompute positions of each character in the ring
        char_positions = {}
        for i, char in enumerate(ring):
            if char not in char_positions:
                char_positions[char] = []
            char_positions[char].append(i)
            
        @lru_cache(None)
        def dp(ring_idx: int, key_idx: int) -> int:
            if key_idx == m:
                return 0
                
            min_steps = float('inf')
            target_char = key[key_idx]
            
            for next_idx in char_positions[target_char]:
                # Calculate the clockwise and anticlockwise distances
                clockwise = (next_idx - ring_idx) % n
                anticlockwise = (ring_idx - next_idx) % n
                
                # Minimum rotation steps to align next_idx
                rotate_steps = min(clockwise, anticlockwise)
                
                # 1 step for pressing the button + remaining steps
                total_steps = rotate_steps + 1 + dp(next_idx, key_idx + 1)
                min_steps = min(min_steps, total_steps)
                
            return min_steps
            
        return dp(0, 0)