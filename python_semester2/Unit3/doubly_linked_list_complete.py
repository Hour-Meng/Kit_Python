"""
UNIT 3 - Doubly Linked List: Complete Reference Implementation
==================================================================
Extends doubly_ll_original.py (which only had insert_at_end and the
two display methods) with every other standard operation: insert at
beginning/position, delete at beginning/end/position/value, search,
and -- the whole POINT of a doubly linked list -- traversal in BOTH
directions.

KEY DIFFERENCE FROM SINGLY LINKED LIST:
    Every node keeps TWO pointers: .next AND .prev. This costs extra
    memory per node, but in exchange:
      - You can traverse backward from any node (impossible in a
        singly linked list without restarting from head)
      - Deleting a node you already have a reference to is O(1),
        since you don't need to separately track "the previous node"
      - insert_at_end() can be O(1) if you keep a tail pointer
        (which is exactly what doubly_ll_original.py already does)
"""


class Dnode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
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
        new_node = Dnode(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def insert_at_end(self, data):
        """Time Complexity: O(1) -- thanks to the tail pointer."""
        new_node = Dnode(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def insert_at_position(self, data, position):
        """Time Complexity: O(n) -- still needs to walk to the position."""
        if position == 0:
            self.insert_at_beginning(data)
            return

        current = self.head
        for _ in range(position - 1):
            if current is None:
                raise IndexError("Position out of bounds")
            current = current.next
        if current is None:
            raise IndexError("Position out of bounds")

        if current is self.tail:               # inserting after the last node
            self.insert_at_end(data)
            return

        new_node = Dnode(data)
        new_node.next = current.next
        new_node.prev = current
        current.next.prev = new_node
        current.next = new_node

    # ------------------------------------------------------------
    # DELETE operations
    # ------------------------------------------------------------
    def delete_at_beginning(self):
        """Time Complexity: O(1)"""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.head.data
        self.head = self.head.next
        if self.head is not None:
            self.head.prev = None
        else:
            self.tail = None                    # list is now empty
        return removed

    def delete_at_end(self):
        """
        Time Complexity: O(1) -- this is where a doubly linked list
        SHINES compared to singly: no need to walk to find the
        second-to-last node, self.tail.prev already IS it.
        """
        if self.tail is None:
            raise IndexError("Cannot delete from an empty list")
        removed = self.tail.data
        self.tail = self.tail.prev
        if self.tail is not None:
            self.tail.next = None
        else:
            self.head = None                    # list is now empty
        return removed

    def delete_by_value(self, value):
        """Time Complexity: O(n) to FIND the node, O(1) to remove it once found."""
        current = self.head
        while current is not None:
            if current.data == value:
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self.head = current.next      # deleting the head
                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev      # deleting the tail
                return True
            current = current.next
        return False

    # ------------------------------------------------------------
    # SEARCH and TRAVERSAL
    # ------------------------------------------------------------
    def search(self, value):
        current = self.head
        position = 0
        while current is not None:
            if current.data == value:
                return position
            current = current.next
            position += 1
        return -1

    def display_forward(self):
        current = self.head
        elements = []
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        print("Forward :", " <-> ".join(elements) if elements else "Empty list")

    def display_backward(self):
        """
        Only possible because of the .prev pointer -- a singly linked
        list CANNOT do this without extra help (like a stack).
        """
        current = self.tail
        elements = []
        while current is not None:
            elements.append(str(current.data))
            current = current.prev
        print("Backward:", " <-> ".join(elements) if elements else "Empty list")

    def display_with_address(self):
        current = self.head
        addr = 400
        boxes = []
        while current is not None:
            prev_addr = addr - 200 if current.prev else 0
            next_addr = addr + 200 if current.next else 0
            boxes.append(f"[ {prev_addr} | {current.data} | {next_addr} ]")
            addr += 200
            current = current.next
        print(" <-> ".join(boxes))


# ------------------------------------------------------------
# DEMO / TEST
# ------------------------------------------------------------
if __name__ == "__main__":
    dll = DoublyLinkedList()

    for value in [10, 20, 30]:
        dll.insert_at_end(value)
    dll.insert_at_beginning(5)
    print("After building [5, 10, 20, 30]:")
    dll.display_forward()      # 5 <-> 10 <-> 20 <-> 30
    dll.display_backward()     # 30 <-> 20 <-> 10 <-> 5   (only possible via .prev!)

    print("\ninsert_at_position(15, 2):")
    dll.insert_at_position(15, 2)
    dll.display_forward()      # 5 <-> 10 <-> 15 <-> 20 <-> 30

    print("\nsearch(20) ->", dll.search(20))

    print("\ndelete_at_beginning() ->", dll.delete_at_beginning())
    dll.display_forward()      # 10 <-> 15 <-> 20 <-> 30

    print("\ndelete_at_end() -> O(1) here, thanks to .prev and the tail pointer")
    print("delete_at_end() ->", dll.delete_at_end())
    dll.display_forward()      # 10 <-> 15 <-> 20

    print("\ndelete_by_value(15) ->", dll.delete_by_value(15))
    dll.display_forward()      # 10 <-> 20

    print("\nAddress-style view:")
    dll.display_with_address()

    print("""
WHY delete_at_end() IS O(1) HERE BUT O(n) FOR A SINGLY LINKED LIST:
  Singly linked list: to delete the last node, you must find the
  SECOND-to-last node first -- and the only way to find it is to walk
  from head all the way to the end. O(n).

  Doubly linked list: self.tail.prev IS the second-to-last node
  already, no walking required. O(1).

  This is the main practical reason to pay the extra memory cost of
  a doubly linked list.
""")
