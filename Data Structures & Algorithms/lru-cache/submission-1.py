class Node:
    def __init__(self, key:int, val:int):
        self.key = key
        self.val = val
        self.prv = None
        self.nxt = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.map_nodes = {}
        self.head = Node(-1,-1)
        self.tail = Node(-1,-1)
        self.tail.prv = self.head
        self.tail.nxt = None
        self.head.nxt = self.tail
        self.head.prv = None


    def get(self, key: int) -> int:
        if key not in self.map_nodes:
            return -1
        node = self.map_nodes[key]
        self.__remove(node)
        self.__add(node)
        return node.val

    def __remove(self , node: Node):
        nxt_node = node.nxt
        prv_node = node.prv
        nxt_node.prv = prv_node
        prv_node.nxt = nxt_node

    def __add(self,node:Node):
        node.nxt = self.head.nxt
        node.prv = self.head
        self.head.nxt.prv = node
        self.head.nxt = node
        


    def put(self, key: int, value: int) -> None:
        if key in self.map_nodes:
            node = self.map_nodes[key]
            node.val = value
            self.__remove(node)
            self.__add(node)
            return
        if self.size == self.capacity:
            del  self.map_nodes[self.tail.prv.key]
            self.__remove(self.tail.prv)
            self.size -=1
        new_node = Node(key,value)
        self.__add(new_node) 
        self.map_nodes[key] = new_node
        self.size +=1
        
