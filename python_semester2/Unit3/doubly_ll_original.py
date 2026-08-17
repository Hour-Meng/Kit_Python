class Dnode:
    def __init__ (self, data):
        self.data = data
        self.next = None
        self.prev = None
class DoublyLinkedList:
    def __init__(self, initial_value = None):
        self.head = None
        self.tail = None
        
        if initial_value is not None:
            for value in initial_value:
                self.insert_at_end(value)
                
                
    def insert_at_end (self, data):
        new_node = Dnode(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node
        
        
    def display(self):
        current = self.head
        element = []
        while current is not None:
            element.append(str(current.data))
            current = current.next
        print("<->".join (element))
        
    def display_with_address(self):
        current = self.head
        addr = 400
        boxes = []
        while current is not None:
            prev_addr = addr - 200 if current.prev else 0
            next_addr = addr + 200 if current.next else 0
            boxes.append(f"[ {prev_addr} | {current.data} | {next_addr} ]")
            addr = addr + 200
            current = current.next
        print(" <-> ".join(boxes))   
 
 
 
my_list = DoublyLinkedList()        

value = [10,50,60,70,51,0,91]
for val in sorted(value): 
    my_list.insert_at_end(val)
"""for val in value:
    my_list.insert_at_end(val)"""
my_list.display()
my_list.display_with_address()
