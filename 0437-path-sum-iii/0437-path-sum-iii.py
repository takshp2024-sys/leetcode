# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        # Dictionary to store the frequency of prefix sums
        # Base case: a prefix sum of 0 has occurred once (before the root)
        prefix_sums = {0: 1}
        self.count = 0
        
        def dfs(node, current_sum):
            if not node:
                return
                
            # Update the current cumulative sum
            current_sum += node.val
            
            # Check if there is a previous prefix sum that makes the path sum equal to targetSum
            if (current_sum - targetSum) in prefix_sums:
                self.count += prefix_sums[current_sum - targetSum]
                
            # Add the current prefix sum to the map
            prefix_sums[current_sum] = prefix_sums.get(current_sum, 0) + 1
            
            # Recurse to the left and right children
            dfs(node.left, current_sum)
            dfs(node.right, current_sum)
            
            # Backtrack: remove the current prefix sum before returning to the parent
            prefix_sums[current_sum] -= 1
            
        dfs(root, 0)
        return self.count