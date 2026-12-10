import random
import math

class Solution:

    def __init__(self, radius: float, x_center: float, y_center: float):
        self.radius = radius
        self.x_center = x_center
        self.y_center = y_center

    def randPoint(self) -> List[float]:
        # Generate a random angle
        theta = random.uniform(0, 2 * math.pi)
        # Generate a random radius with square root for uniform distribution
        r = self.radius * math.sqrt(random.uniform(0, 1))
        
        # Calculate x and y coordinates
        x = self.x_center + r * math.cos(theta)
        y = self.y_center + r * math.sin(theta)
        
        return [x, y]