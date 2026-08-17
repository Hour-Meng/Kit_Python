class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
class LinkedList:
    def __init__(self):
        self.head = None
        
    def set(self, index, data):
        ptr = self.head
        for i in range (index):
            if ptr is None:
                raise IndexError("Index out of bounds")
            ptr = ptr.next
        if ptr is Node:
            raise IndexError("Index out of bound")
        ptr.data = data
    
    def display(self):
        ptr = self.head
        while ptr:
            print(ptr.data, end=" -> ")
            ptr = ptr.next
        print("None")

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

    print("\nSetting specific index: ")
    ll.set(2, 1000)
    ll.display()  # Display the updated linked list
