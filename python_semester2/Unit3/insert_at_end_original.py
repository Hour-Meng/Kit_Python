class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
class LinkedList:
    def __init__(self):
        self.head = None
        
    def insert_at_end(self, data):
        new_node = Node(data)   #create a new node with the given data
        if not self.head:   
            self.head = new_node  #if the linked list is empty, set the new node as the head
            return
        ptr = self.head  #start from the head of the linked list
        while ptr.next:   #traverse to the end of the linked list
            ptr = ptr.next
        ptr.next = new_node  #set the next of the last node to the new node
        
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

    print("\nInserting at the end: ")
    ll.insert_at_end(1000)
    ll.display()  # Display the updated linked list
