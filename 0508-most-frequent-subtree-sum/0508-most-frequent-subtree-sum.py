# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> List[int]:
        # Dictionary to store the frequency of each subtree sum
        sum_counts = {}
        
        def dfs(node):
            if not node:
                return 0
                
            # Calculate the subtree sum
            left_sum = dfs(node.left)
            right_sum = dfs(node.right)
            subtree_sum = left_sum + right_sum + node.val
            
            # Update the frequency in the map
            sum_counts[subtree_sum] = sum_counts.get(subtree_sum, 0) + 1
            
            return subtree_sum
            
        dfs(root)
        
        # Find the maximum frequency
        max_freq = max(sum_counts.values())
        
        # Return all sums with the maximum frequency
        return [sub_sum for sub_sum, count in sum_counts.items() if count == max_freq]