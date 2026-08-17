"""
DSA - Unit III: Linked List
Classroom Activity: Insert at Position & Delete by Value -- SOLUTION KEY
--------------------------------------------------------------------------
This is the completed version of sample_worksheet_original.py, for your
reference / to check students' answers against. Only the two TODO
methods have changed; everything else is untouched from the worksheet.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def search(self, value):
        current = self.head
        position = 0
        while current is not None:
            if current.data == value:
                return position
            current = current.next
            position += 1
        return -1

    def display(self):
        current = self.head
        elements = []
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        print(' -> '.join(elements) if elements else 'Empty list')

    # ------------------------------------------------------------
    # SOLUTION 1: INSERT AT A GIVEN POSITION (0-indexed)
    # ------------------------------------------------------------
    def insert_at_position(self, data, position):
        # Special case: inserting at the front has no "previous" node,
        # so reuse the method that already handles that.
        if position == 0:
            self.insert_at_beginning(data)
            return

        new_node = Node(data)
        current = self.head

        # Walk to the node JUST BEFORE the target position.
        # To land one before index `position`, we take (position - 1) steps.
        for _ in range(position - 1):
            if current is None:
                raise IndexError("Position out of bounds")
            current = current.next

        if current is None:
            raise IndexError("Position out of bounds")

        # ORDER MATTERS: save current.next into new_node FIRST,
        # otherwise we'd lose the rest of the list when we overwrite
        # current.next on the next line.
        new_node.next = current.next
        current.next = new_node

    # ------------------------------------------------------------
    # SOLUTION 2: DELETE BY VALUE
    # ------------------------------------------------------------
    def delete_by_value(self, value):
        if self.head is None:
            return False   # nothing to delete

        # Special case: the value is in the head node itself --
        # there's no "previous" node, so just move head forward.
        if self.head.data == value:
            self.head = self.head.next
            return True

        # General case: walk TWO pointers together, `previous` trailing
        # one step behind `current`, until we find the value.
        previous = self.head
        current = self.head.next
        while current is not None:
            if current.data == value:
                previous.next = current.next   # skip over `current`
                return True
            previous = current
            current = current.next

        return False   # value never found


# ------------------------------------------------------------
# TEST -- same test as the worksheet; now it produces the
# EXPECTED output because both methods are implemented.
# ------------------------------------------------------------
if __name__ == "__main__":
    ll = LinkedList()
    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)
    ll.insert_at_beginning(5)

    ll.insert_at_position(15, 2)
    ll.display()                     # 5 -> 10 -> 15 -> 20 -> 30

    ll.delete_by_value(15)
    ll.display()                     # 5 -> 10 -> 20 -> 30

    print(ll.search(20))             # 2

    print("\nExtra edge-case checks:")
    ll.insert_at_position(0, 0)      # insert at the very front
    ll.display()                     # 0 -> 5 -> 10 -> 20 -> 30

    print("delete_by_value(999) ->", ll.delete_by_value(999), " (not in list)")
    print("delete_by_value(30)  ->", ll.delete_by_value(30), "  (last node)")
    ll.display()                     # 0 -> 5 -> 10 -> 20
