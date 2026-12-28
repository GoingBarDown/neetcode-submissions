class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val

class LRUCache:
    
    def __init__(self, capacity: int):
        self.cap = capacity
        # key: node value: pointer?
        self.cache = {}

        # left = LRU, right = MRU
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.next, self.right.prev = self.right, self.left
        

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        else:
            return -1
    
    # manipulates prev and next
    def insert(self, node):
        prev, next = self.right.prev, self.right
        prev.next, next.prev = node, node
        node.next, node.prev = next, prev
        

    def remove(self, node):
        prev, next = node.prev, node.next
        prev.next, next.prev = node.next, node.prev

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
        
