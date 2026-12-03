# """
# This is the interface that allows for creating nested lists.
# You should not implement it, or speculate about its implementation
# """
#class NestedInteger:
#    def __init__(self, value=None):
#        """
#        If value is not specified, initializes an empty list.
#        Otherwise initializes a single integer equal to value.
#        """
#
#    def isInteger(self):
#        """
#        @return True if this NestedInteger holds a single integer, rather than a nested list.
#        """
#
#    def add(self, elem):
#        """
#        Set this NestedInteger to hold a nested list and adds a nested integer elem to it.
#        """
#
#    def setInteger(self, value):
#        """
#        Set this NestedInteger to hold a single integer equal to value.
#        """
#
#    def getInteger(self):
#        """
#        @return the single integer that this NestedInteger holds, if it holds a single integer
#        Return None if this NestedInteger holds a nested list
#        """
#
#    def getList(self):
#        """
#        @return the nested list that this NestedInteger holds, if it holds a nested list
#        Return None if this NestedInteger holds a single integer
#        """

class Solution:
    def deserialize(self, s: str) -> NestedInteger:
        # If the string doesn't start with '[', it's just a single integer
        if s[0] != '[':
            return NestedInteger(int(s))
            
        stack = []
        i = 0
        n = len(s)
        
        while i < n:
            char = s[i]
            
            if char == '[':
                # Start a new nested list
                stack.append(NestedInteger())
                i += 1
            elif char == ']':
                # Finish the current nested list
                top = stack.pop()
                if stack:
                    stack[-1].add(top)
                else:
                    return top
                i += 1
            elif char == ',':
                # Skip commas
                i += 1
            else:
                # Parse the integer (which may be negative)
                start = i
                if char == '-':
                    i += 1
                while i < n and s[i].isdigit():
                    i += 1
                num = int(s[start:i])
                stack[-1].add(NestedInteger(num))
                
        return stack[0]