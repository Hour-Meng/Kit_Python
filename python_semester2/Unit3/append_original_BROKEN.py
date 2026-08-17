# NOTE FROM CLAUDE: This file was uploaded with a syntax error --
# the append() method was left unfinished (line: "new_node = " with
# nothing after it). Preserved EXACTLY as uploaded so you can show
# students what an incomplete method looks like. See
# append_fixed.py in this same folder for the working version.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
class LinkedList:
    def __init__(self):
        self.head = None
        
    def append(self, data):
        new_node = 
        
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
    ll.display()    
