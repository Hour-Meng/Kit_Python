class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
class LinkedList:
    def __init__(self):
        self.head = None
        
    def get(self, index):
        ptr = self.head
        for i in range (index):
            if ptr is None:
                raise IndexError("Index out of bounds")
            ptr = ptr.next
        if ptr is Node:
            raise IndexError("Index out of bound")
        return ptr.data
        
   #driver code     
if __name__ == "__main__":
    ll = LinkedList()
    
    node1 = Node(10)
    node2 = Node(20)
    node3 = Node(30)
    
    # Manually link the nodes
    ll.head = node1
    node1.next = node2
    node2.next = node3

    print("\nFetching specific index includes: ")
    print(f"Index 0: {ll.get(0)}")
    print(f"Index 1: {ll.get(1)}")
    print(f"Index 2: {ll.get(2)}")
    
    print(ll.get(2))
