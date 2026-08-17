class Cnode:
    def __init__ (self, data):
        self.data = data
        self.next = None
        self.prev = None
class circularLinkedList:
    def __init__(self, initial_value = None):
        self.head = None
        self.tail = None
        
        if initial_value is not None:
            for value in initial_value:
                self.insert_at_end(value)
                
                
    def insert_at_end (self, data):
        new_node = Cnode(data)
        if self.head is None:
            self.head = self.tail = new_node
            new_node.next = new_node
            new_node.prev = new_node
            return
        new_node.prev = self.tail
        new_node.next = self.head
        self.tail.next = new_node
        self.head.prev = new_node
        self.tail = new_node
        
        
    def display(self):
        current = self.head
        element = []
        while True:
            element.append(str(current.data))
            current = current.next
            if current is self.head:
                break
        print("<->".join (element))
        
    def display_with_address(self):
        count = 0
        current = self.head
        while True:
            count = count +1
            current = current.next
            if current is self.head:
                break
        last_addr = 400 +(count - 1) * 200
        
        current = self.head
        addr = 400
        boxes = []
        while True:
            prev_addr = addr - 200 if current.prev is not self.tail else last_addr
            next_addr = addr + 200 if current.next is not self.head else 400
            boxes.append(f"[ {prev_addr} | {current.data} | {next_addr} ]")
            addr = addr + 200
            current = current.next
            if current is self.head:
                break
        print(" <-> ".join(boxes))   
 
 
 
my_list = circularLinkedList()        

value = [10,50,60,70,51,0,91]
for val in sorted(value): 
    my_list.insert_at_end(val)
"""for val in value:
    my_list.insert_at_end(val)"""
my_list.display()
my_list.display_with_address()
