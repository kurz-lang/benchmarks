# A search tree: 300,000 numbers go in, then a million are looked up.
class Node:
    __slots__ = ("key", "count", "left", "right")

    def __init__(self, key):
        self.key = key
        self.count = 1
        self.left = None
        self.right = None


seed = 5


def next_random():
    global seed
    seed = seed * 16807 % 2147483647
    return seed % 1000000


root = Node(500000)


def insert(key):
    node = root
    while node.key != key:
        if key < node.key:
            if node.left is None:
                node.left = Node(key)
                return
            node = node.left
        else:
            if node.right is None:
                node.right = Node(key)
                return
            node = node.right
    node.count += 1


def find(key):
    node = root
    while node:
        if node.key == key:
            return node.count
        node = node.left if key < node.key else node.right
    return 0


def depth(node):
    return 1 + max(depth(node.left), depth(node.right)) if node else 0


for _ in range(300000):
    insert(next_random())
print("found", sum(find(next_random()) for _ in range(1000000)), "depth", depth(root))
