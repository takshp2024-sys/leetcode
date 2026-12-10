# The rand7() API is already defined for you.
# def rand7():
# @return a random integer in the range 1 to 7

class Solution:
    def rand10(self):
        """
        :rtype: int
        """
        while True:
            # Generate a uniform number in the range [1, 49]
            row = rand7()
            col = rand7()
            num = (row - 1) * 7 + col
            
            # We only accept numbers in the range [1, 40]
            if num <= 40:
                # Map the number to the range [1, 10]
                return (num - 1) % 10 + 1