"""
UNIT 3 - Circular DOUBLY Linked List: Complete Reference Implementation
============================================================================
Extends circular_ll.py (which only had insert_at_end and the two
display methods -- including the clever display_with_address() address
simulation, kept as-is below) with insert_at_beginning, delete
operations, and search.

This is what your uploaded circular_ll.py actually builds: every node
has BOTH .next and .prev, AND the list loops around (tail.next = head,
head.prev = tail) instead of ending in None. It combines the benefits
of doubly linked lists (backward traversal, O(1) delete at both ends)
with the "no start or end" property of circular lists.
"""


class Cnode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class CircularDoublyLinkedList:
    def __init__(self, initial_values=None):
        self.head = None
        self.tail = None
        if initial_values is not None:
            for value in initial_values:
                self.insert_at_end(value)

    def is_empty(self):
        return self.head is None

    # ------------------------------------------------------------
    # INSERT operations
    # ------------------------------------------------------------
    def insert_at_beginning(self, data):
        """Time Complexity: O(1)"""
        new_node = Cnode(data)
        if self.head is None:
            self.head = self.tail = new_node
            new_node.next = new_node.prev = new_node
            return
        new_node.next = self.head
        new_node.prev = self.tail
        self.head.prev = new_node
        self.tail.next = new_node
        self.head = new_node

    def insert_at_end(self, data):
        """Time Complexity: O(1) -- same as circular_ll.py's original."""
        new_node = Cnode(data)
        if self.head is None:
            self.head = self.tail = new_node
            new_node.next = new_node.prev = new_node
            return
        new_node.prev = self.tail
        new_node.next = self.head
        self.tail.next = new_node
        self.head.prev = new_node
        self.tail = new_node

    # ------------------------------------------------------------
    # DELETE operations -- O(1) at BOTH ends, thanks to .prev + circularity
    # ------------------------------------------------------------
    def delete_at_beginning(self):
        """Time Complexity: O(1)"""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.head.data
        if self.head is self.tail:              # only one node
            self.head = self.tail = None
            return removed
        self.head = self.head.next
        self.head.prev = self.tail
        self.tail.next = self.head
        return removed

    def delete_at_end(self):
        """
        Time Complexity: O(1) -- unlike circular SINGLY, we don't need
        to walk to find the node before tail; self.tail.prev already
        IS it.
        """
        if self.tail is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.tail.data
        if self.head is self.tail:
            self.head = self.tail = None
            return removed
        self.tail = self.tail.prev
        self.tail.next = self.head
        self.head.prev = self.tail
        return removed

    def delete_by_value(self, value):
        """Time Complexity: O(n) to find the node, O(1) to remove it."""
        if self.head is None:
            return False
        current = self.head
        while True:
            if current.data == value:
                if current is self.head and current is self.tail:
                    self.head = self.tail = None
                elif current is self.head:
                    self.head = current.next
                    self.head.prev = self.tail
                    self.tail.next = self.head
                elif current is self.tail:
                    self.tail = current.prev
                    self.tail.next = self.head
                    self.head.prev = self.tail
                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev
                return True
            current = current.next
            if current is self.head:
                return False

    # ------------------------------------------------------------
    # SEARCH and DISPLAY
    # ------------------------------------------------------------
    def search(self, value):
        if self.head is None:
            return -1
        current = self.head
        position = 0
        while True:
            if current.data == value:
                return position
            current = current.next
            position += 1
            if current is self.head:
                return -1

    def display(self):
        """(Same as circular_ll.py's original display())"""
        if self.head is None:
            print("Empty list")
            return
        current = self.head
        elements = []
        while True:
            elements.append(str(current.data))
            current = current.next
            if current is self.head:
                break
        print(" <-> ".join(elements) + "  (back to head)")

    def display_with_address(self):
        """(Same address-simulation display as circular_ll.py's original)"""
        if self.head is None:
            print("Empty list")
            return
        count = 0
        current = self.head
        while True:
            count += 1
            current = current.next
            if current is self.head:
                break
        last_addr = 400 + (count - 1) * 200

        current = self.head
        addr = 400
        boxes = []
        while True:
            prev_addr = addr - 200 if current.prev is not self.tail else last_addr
            next_addr = addr + 200 if current.next is not self.head else 400
            boxes.append(f"[ {prev_addr} | {current.data} | {next_addr} ]")
            addr += 200
            current = current.next
            if current is self.head:
                break
        print(" <-> ".join(boxes))


# ------------------------------------------------------------
# DEMO / TEST
# ------------------------------------------------------------
if __name__ == "__main__":
    cdll = CircularDoublyLinkedList()

    for value in [10, 20, 30]:
        cdll.insert_at_end(value)
    cdll.insert_at_beginning(5)
    print("After building [5, 10, 20, 30]:")
    cdll.display()

    print("\ninsert_at_beginning(1):")
    cdll.insert_at_beginning(1)
    cdll.display()

    print("\nsearch(20) ->", cdll.search(20))

    print("\ndelete_at_beginning() ->", cdll.delete_at_beginning())
    cdll.display()

    print("delete_at_end() ->", cdll.delete_at_end())
    cdll.display()

    print("delete_by_value(20) ->", cdll.delete_by_value(20))
    cdll.display()

    print("\nAddress-style view:")
    cdll.display_with_address()
