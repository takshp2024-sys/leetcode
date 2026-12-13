# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def findMode(self, root: TreeNode | None) -> list[int]:
        prev_val: int | None = None
        curr_count = 0
        max_count = 0
        modes: list[int] = []

        def inorder(node: TreeNode | None) -> None:
            nonlocal prev_val, curr_count, max_count, modes
            if node is None:
                return

            inorder(node.left)

            if node.val == prev_val:
                curr_count += 1
            else:
                prev_val = node.val
                curr_count = 1

            if curr_count > max_count:
                max_count = curr_count
                modes = [node.val]
            elif curr_count == max_count:
                modes.append(node.val)

            inorder(node.right)

        inorder(root)
        return modes