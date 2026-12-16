from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        res: list[int] = []
        queue = deque([root])

        while queue:
            level_size = len(queue)
            max_val = float("-inf")

            for _ in range(level_size):
                node = queue.popleft()
                if node.val > max_val:
                    max_val = node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            res.append(int(max_val))

        return res