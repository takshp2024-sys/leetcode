# """
# This is the interface that allows for creating nested lists.
# You should not implement it, or speculate about its implementation
# """
#class NestedInteger:
#    def isInteger(self) -> bool:
#        ...
#    def getInteger(self) -> int:
#        ...
#    def getList(self) -> [NestedInteger]:
#        ...

class NestedIterator:
    def __init__(self, nestedList: [NestedInteger]):
        # Initialize a stack with the elements in reverse order
        self.stack = nestedList[::-1]
        
    def next(self) -> int:
        # Since hasNext() ensures the top is an integer, we can just pop and return it
        return self.stack.pop().getInteger()
        
    def hasNext(self) -> bool:
        # Process the stack until we find an integer at the top or the stack is empty
        while self.stack:
            top = self.stack[-1]
            if top.isInteger():
                return True
            # If the top is a list, pop it and push its elements in reverse order
            self.stack.pop()
            self.stack.extend(top.getList()[::-1])
            
        return False

# Your NestedIterator object will be instantiated and called as such:
# i, v = NestedIterator(nestedList), []
# while i.hasNext(): v.append(i.next())