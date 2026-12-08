# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
            
        # Search for the node
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            # Node found
            # Case 1 & 2: Node has at most one child
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
                
            # Case 3: Node has two children
            # Find the in-order successor (smallest node in the right subtree)
            successor = root.right
            while successor.left:
                successor = successor.left
                
            # Replace the current node's value with the successor's value
            root.val = successor.val
            
            # Delete the successor from the right subtree
            root.right = self.deleteNode(root.right, successor.val)
            
        return root