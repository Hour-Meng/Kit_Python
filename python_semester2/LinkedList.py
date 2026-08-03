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
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # insert at the end

    def insert_at_end(self, data):
        new_node = Node(data)

        if not new_node:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node


    # insert at the given index

    def add_at_index(self,data,index):
        new_node = Node(data)
        if index < 0 or index >= self.get_length():
            raise Exception("invalid input")
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return
        #code is good upto here
        count = 0
        curr = self.head
        while curr:
            if count == index-1:
                new_node = curr.next
                break
            curr = curr.next 
            count +=1 

    def get_length(self):

        if not self.head: # if empty return 0
            return 0
        
        curr = self.head
        count = 1

        while curr.next is not None:
            curr = curr.next
            count += 1

        return count

    def my_index(self, data, index):

        new_node = Node(data)

        if index < 0 or index > self.get_length():
            return print("Invalid")
        
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return

        curr = self.head
        count = 0

        while count < self.get_length():
            if count == index - 1:
                new_node.next = curr.next
                curr.next = new_node

            curr = curr.next
            count += 1
    
    def end_my(self, data):
        new_node = Node(data)

        if not self.head:
            new_node.next = self.head
            self.head = new_node
            return
        
        curr = self.head

        while curr.next is not None: # curr.next: and curr.next is not None: is the same, just one is shorter
            curr = curr.next

        curr.next = new_node

    # just for review
    def add_my_own(self, value, index):

        if index < 0 or index > self.get_length():
            return "Not Valid"

        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return self.head


        count = 0
        curr = self.head

        while count < index - 1:
            count += 1
            curr = curr.next

        new_node.next = curr.next
        curr.next = new_node

        return self.head

        
ls = LinkedList()
ls.append(10)
ls.append(20)
ls.append(30)

ls.insert_at_beginning(40)
ls.insert_at_end(50)
ls.my_index(12, 5)
ls.end_my(98)
print(ls.get_length())

ls.display()
