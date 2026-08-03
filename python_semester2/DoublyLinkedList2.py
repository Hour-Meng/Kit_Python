class Node:

    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    # default initial_value is None ( when no one gives it the value )
    def __init__(self, initial_value = None):

        self.head = None
        self.tail = None

        # bulk insertion
        if initial_value:

            for value in initial_value:
                self.inset_at_end(value)

    def inset_at_end(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = self.tail = new_node
            return

        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def display(self):
        curr = self.head
        element = []
        while curr:
            element.append(str(curr.data))
            curr = curr.next

        print(" <-> ".join(element), end=" <-> None\n")


"""my_list = DoublyLinkedList()
value = [10,20,30,40]

for val in value:
    my_list.inset_at_end(value)

my_list.display()"""


ls = DoublyLinkedList([10,30,40,50,90])


ls.display()
