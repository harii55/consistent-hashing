from consistent_hashing import ConsistentHashRing, Node

ring = ConsistentHashRing(total_slots=100)

nodeA = Node("A", "192.168.1.1")
nodeB = Node("B", "192.161.1.2")
nodeC = Node("C", "192.165.2.3")

ring.add_node(nodeA)
ring.add_node(nodeB)
ring.add_node(nodeC)

# Route some files
for f in ["fabc.txt", "fdef.txt", "fghi.txt", "fjkl.txt", "foam.txt"]:
    node = ring.get_node(f)
    print(f"{f} : Node {node.name}")

# Remove a node — its files automatically reroute to the next clockwise node
ring.remove_node(nodeB)
print("\nAfter removing NodeB:")
for f in ["fabc.txt", "fdef.txt", "fghi.txt", "fjkl.txt", "foam.txt"]:
    node = ring.get_node(f)
    print(f"{f} : Node {node.name}")
