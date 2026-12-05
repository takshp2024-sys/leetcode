class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        # Sort by height descending, and if heights are equal, sort by k ascending
        people.sort(key=lambda x: (-x[0], x[1]))
        
        result = []
        for person in people:
            # Insert the person at their k index
            result.insert(person[1], person)
            
        return result