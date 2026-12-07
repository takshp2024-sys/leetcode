# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encodes a tree to a single string."""
        def preorder(node):
            if not node:
                return []
            return [str(node.val)] + preorder(node.left) + preorder(node.right)
            
        return ",".join(preorder(root))

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded data to tree."""
        if not data:
            return None
            
        values = [int(x) for x in data.split(",")]
        
        def build(min_val, max_val):
            nonlocal index
            if index == len(values):
                return None
                
            val = values[index]
            # If the current value violates the BST property, it belongs to another branch
            if val < min_val or val > max_val:
                return None
                
            node = TreeNode(val)
            index += 1
            
            # The left subtree can only contain values less than 'val'
            node.left = build(min_val, val)
            # The right subtree can only contain values greater than 'val'
            node.right = build(val, max_val)
            
            return node
            
        index = 0
        return build(float('-inf'), float('inf'))