class Node:
    def __init__(self, freq):
        self.freq = freq
        self.keys = set()
        self.prev = None
        self.next = None

class AllOne:

    def __init__(self):
        # Dummy head and tail to simplify edge cases
        self.head = Node(0)
        self.tail = Node(float('inf'))
        self.head.next = self.tail
        self.tail.prev = self.head
        # Map key -> Node (which contains the frequency and the set of keys)
        self.key_to_node = {}

    def _add_node_after(self, prev_node, freq):
        """Helper function to insert a new node with given frequency after prev_node."""
        new_node = Node(freq)
        new_node.prev = prev_node
        new_node.next = prev_node.next
        prev_node.next.prev = new_node
        prev_node.next = new_node
        return new_node

    def _remove_node(self, node):
        """Helper function to remove a node from the linked list."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def inc(self, key: str) -> None:
        if key not in self.key_to_node:
            # Key is new, check if the first node has frequency 1
            if self.head.next.freq != 1:
                self._add_node_after(self.head, 1)
            self.head.next.keys.add(key)
            self.key_to_node[key] = self.head.next
        else:
            # Key exists, move it to the next frequency
            curr_node = self.key_to_node[key]
            next_node = curr_node.next
            target_freq = curr_node.freq + 1
            
            # If the next node doesn't have the target frequency, create it
            if next_node.freq != target_freq:
                next_node = self._add_node_after(curr_node, target_freq)
                
            next_node.keys.add(key)
            self.key_to_node[key] = next_node
            
            # Remove the key from the current node
            curr_node.keys.remove(key)
            if not curr_node.keys:
                self._remove_node(curr_node)

    def dec(self, key: str) -> None:
        curr_node = self.key_to_node[key]
        target_freq = curr_node.freq - 1
        
        if target_freq == 0:
            # Key is removed entirely
            del self.key_to_node[key]
        else:
            # Move to the previous frequency node
            prev_node = curr_node.prev
            if prev_node.freq != target_freq:
                prev_node = self._add_node_after(curr_node.prev, target_freq)
                
            prev_node.keys.add(key)
            self.key_to_node[key] = prev_node
            
        # Remove the key from the current node
        curr_node.keys.remove(key)
        if not curr_node.keys:
            self._remove_node(curr_node)

    def getMaxKey(self) -> str:
        if self.tail.prev == self.head:
            return ""
        # Return any key from the last node (highest frequency)
        return next(iter(self.tail.prev.keys))

    def getMinKey(self) -> str:
        if self.head.next == self.tail:
            return ""
        # Return any key from the first node (lowest frequency)
        return next(iter(self.head.next.keys))