# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        def dfs(node: Optional[TreeNode]) -> tuple[int, int]:
            # Base case: if node is None, both values are 0
            if not node:
                return 0, 0
                
            # Recursively get the values for left and right subtrees
            left_rob, left_not_rob = dfs(node.left)
            right_rob, right_not_rob = dfs(node.right)
            
            # If we rob the current node, we cannot rob its children
            rob_current = node.val + left_not_rob + right_not_rob
            
            # If we don't rob the current node, we take the maximum from its children
            not_rob_current = max(left_rob, left_not_rob) + max(right_rob, right_not_rob)
            
            return rob_current, not_rob_current
            
        rob_root, not_rob_root = dfs(root)
        return max(rob_root, not_rob_root)