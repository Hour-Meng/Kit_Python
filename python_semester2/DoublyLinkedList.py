class Node:
    def __init__(self, data):

        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:

    def __init__(self):

        self.head = None
        self.tail = None

    def get_len(self):
        count = 0
        curr = self.head

        while curr:
            count += 1
            curr = curr.next


        return count


    def inset_at_end(self, data):

        new_node = Node(data)
        curr = self.head

        # if head doesn't exist
        if not curr:
            self.head = self.tail = new_node

            return self.head


        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node


    def display(self):
        curr = self.head

        if not curr:
            return print(None)

        while curr:
            print(curr.data, end = " <--> ")
            curr = curr.next

        print(None)

    def display_at_address(self, address):
        curr = self.head

        for i in range(address-1):
            curr = curr.next

        return curr.data


dll = DoublyLinkedList()
dll.inset_at_end(10)
dll.inset_at_end(20)
dll.inset_at_end(30)
dll.display()
print(dll.display_at_address(2))
