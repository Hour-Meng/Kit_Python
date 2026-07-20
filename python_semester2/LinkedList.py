class Node():
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList():
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return
        
        current = self.head

        while current.next:
            current = current.next
        
        current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.data, end = "->")
            current = current.next

        print("None")



    def traversal(self, head, data):
        current = head
        while current is not None:
            print(current, data, "->")
            current = current.next

        print("None")

    # insert at the beginning
    def insert_at_beginning(self, head, data):
        new_node = Node(data)
        new_node.next = head
        head = new_node

    # insert at the end

    def insert_at_end(self, data):

        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return
        
        current = new_node.next

        while current.next:
            current = current.next

        current.next = new_node



ls = Node(1,2,3,4)

