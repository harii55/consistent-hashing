import mmh3
from bisect import bisect_left, bisect_right

def hash_fn(key: str, total_slots: int) -> int: 
  hash_int = mmh3.hash(key, signed=False)
  # turn any string into a number that fits within our ring size
  return hash_int % total_slots

class Node:
    def __init__(self, name=None, host=None):
        self.name = name
        self.host = host

class ConsistentHashRing:
    def __init__(self, total_slots=50):
        self.positions = []             # slot numbers where nodes sit, always sorted
        self.nodes = []                 # node objects; positions[i] belongs to nodes[i]
        self.total_slots = total_slots  # ring has this many slots (like a clock with N numbers)

    def add_node(self, node: Node) -> int:
        if len(self.positions) == self.total_slots:
            raise Exception("Ring is full")

        # figure out which slot this node's IP maps to
        pos = hash_fn(node.host, self.total_slots)

        # find where to insert so the list stays sorted
        # bisect_right lands after pos, so positions[index-1] == pos means collision
        index = bisect_right(self.positions, pos)

        # if the slot just before our insertion point is the same, two nodes want the same spot
        if index > 0 and self.positions[index - 1] == pos:
            raise Exception("Collision: another node already occupies this position")

        # add slot number and node at the same index so they stay in sync
        self.positions.insert(index, pos)
        self.nodes.insert(index, node)

        return pos

    def remove_node(self, node: Node) -> int:
        if not self.positions:
            raise Exception("Ring is empty")

        pos = hash_fn(node.host, self.total_slots)

        # bisect_left lands directly on the value if it exists
        # so positions[index] should equal pos if the node is actually here
        index = bisect_left(self.positions, pos)

        if index >= len(self.positions) or self.positions[index] != pos:
            raise Exception("Node does not exist on the ring")

        self.positions.pop(index)
        self.nodes.pop(index)

        return pos

    def get_node(self, key: str) -> Node:
        if not self.positions:
            raise Exception("Ring is empty")

        pos = hash_fn(key, self.total_slots)

        # go clockwise from the key's position and find the first node we hit
        index = bisect_right(self.positions, pos)

        # if we went past the last node, loop back to the first (as ring wraps around)
        if index == len(self.positions):
            index = 0

        return self.nodes[index]




