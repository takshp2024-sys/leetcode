from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        prev_val: Optional[int] = None
        min_diff = float("inf")

        def inorder(node: Optional[TreeNode]) -> None:
            nonlocal prev_val, min_diff
            if not node:
                return

            inorder(node.left)

            if prev_val is not None:
                min_diff = min(min_diff, node.val - prev_val)
            prev_val = node.val

            inorder(node.right)

        inorder(root)
        return int(min_diff)