class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
class LinkedList:
    def __init__(self):
        self.head = None
        
    def insert_at_beginning(self, data):
        new_node = Node(data)   #create a new node with the given data
        new_node.next = self.head  # Set the next of the new node to the current head
        self.head = new_node  # Update the head to the new node
        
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

    print("\nInserting at the beginning: ")
    ll.insert_at_beginning(1000)
    ll.display()  # Display the updated linked list
