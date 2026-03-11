import mmh3
from bisect import bisect_left, bisect_right

def hash_fn(key: str, total_slots: int) -> int: 
  hash_int = mmh3.hash(key, signed=False)
  return hash_int % total_slots

class Node:
    def __init__(self, name=None, host=None):
        self.name = name
        self.host = host

class ConsistentHashingRing:
    def __init__(self):
        self.positions = []
        self.nodes = []
        self.total_slots = 50

    def add_node(self, node:Node) -> int:
        if len(self.positions) == self.total_slots:
            raise Exception("Hash space is full")

        pos = hash_fn(node.host, self.total_slots)
        index = bisect_right(self.positions, pos)

        if index > 0 and self.positions[index-1] == pos:
            raise Exception("Collision occurred")
        
        self.positions.insert(index, pos)
        self.nodes.insert(index, node)

        return pos

    def remove_node(self, node:Node) -> int:
        if not self.positions:
            raise Exception("Hash space is empty")

        pos = hash_fn(node.host, self.total_slots)
        index = bisect_left(self.positions, pos)

        if index >= len(self.positions) or self.positions[index] != pos:
            raise Exception("Node does not exist on the ring")
        
        self.positions.pop(index)
        self.nodes.pop(index)

        return pos
    
    def get_node(self, key:str) -> Node:
        if not self.positions:
            raise Exception("Hash space is empty")

        pos = hash_fn(key, self.total_slots)
        index = bisect_right(self.positions, pos) 

        if index == len(self.positions):
            index = 0

        return self.nodes[index]


            

