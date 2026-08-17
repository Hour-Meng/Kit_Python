"""
UNIT 3 - Circular SINGLY Linked List
=======================================
IMPORTANT NOTE ON YOUR UPLOADED FILE:
    circular_ll.py implements a circular DOUBLY linked list (each
    Cnode has both .next AND .prev, wired in a loop both ways). Your
    syllabus lists THREE separate types -- singly, circular, doubly --
    so "circular" on its own usually means CIRCULAR SINGLY: nodes have
    ONLY a .next pointer, and the last node's .next loops back to head
    instead of being None. This file implements exactly that type.
    (See circular_doubly_linked_list_complete.py for the other kind,
    matching what circular_ll.py actually built.)

WHAT MAKES IT "CIRCULAR":
    A normal singly linked list's last node has .next = None.
    A circular singly linked list's last node has .next = head instead
    -- there is NO None anywhere in the list, so traversal loops need a
    different stopping condition (stop when you're BACK at the start,
    not when you hit None).
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularSinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None      # keeping a tail pointer makes insert_at_end O(1)

    def is_empty(self):
        return self.head is None

    # ------------------------------------------------------------
    # INSERT operations
    # ------------------------------------------------------------
    def insert_at_beginning(self, data):
        """Time Complexity: O(1)"""
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
            new_node.next = new_node          # points to itself -- circular of size 1
            return
        new_node.next = self.head
        self.head = new_node
        self.tail.next = self.head            # re-close the loop at the (unchanged) tail

    def insert_at_end(self, data):
        """Time Complexity: O(1) -- thanks to the tail pointer."""
        new_node = Node(data)
        if self.head is None:
            self.insert_at_beginning(data)
            return
        new_node.next = self.head             # new node closes the loop
        self.tail.next = new_node
        self.tail = new_node

    # ------------------------------------------------------------
    # DELETE operations
    # ------------------------------------------------------------
    def delete_at_beginning(self):
        """Time Complexity: O(1)"""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        if self.head is self.tail:              # only one node in the list
            removed = self.head.data
            self.head = self.tail = None
            return removed
        removed = self.head.data
        self.head = self.head.next
        self.tail.next = self.head              # tail must re-point to new head
        return removed

    def delete_at_end(self):
        """
        Time Complexity: O(n) -- a circular SINGLY list still has no
        way to reach "the node before tail" except by walking from
        head. (A circular DOUBLY list fixes this, same as a plain
        doubly linked list does.)
        """
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        if self.head is self.tail:
            removed = self.head.data
            self.head = self.tail = None
            return removed
        current = self.head
        while current.next is not self.tail:    # walk to second-to-last node
            current = current.next
        removed = self.tail.data
        current.next = self.head                # close the loop, skipping old tail
        self.tail = current
        return removed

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
            if current is self.head:            # completed a full loop
                return -1

    def display(self):
        """
        NOTE THE STOPPING CONDITION: "while current is not head" (after
        the first step), NOT "while current is not None" -- there IS no
        None in a circular list, so that classic while-loop would spin
        forever.
        """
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
        print(" -> ".join(elements) + " -> (back to head)")


# ------------------------------------------------------------
# DEMO / TEST
# ------------------------------------------------------------
if __name__ == "__main__":
    cll = CircularSinglyLinkedList()

    for value in [10, 20, 30]:
        cll.insert_at_end(value)
    print("After inserting 10, 20, 30 at end:")
    cll.display()                       # 10 -> 20 -> 30 -> (back to head)

    cll.insert_at_beginning(5)
    print("\nAfter insert_at_beginning(5):")
    cll.display()                       # 5 -> 10 -> 20 -> 30 -> (back to head)

    print("\nsearch(20) ->", cll.search(20))
    print("search(999) ->", cll.search(999))

    print("\ndelete_at_beginning() ->", cll.delete_at_beginning())
    cll.display()                       # 10 -> 20 -> 30 -> (back to head)

    print("\ndelete_at_end() ->", cll.delete_at_end())
    cll.display()                       # 10 -> 20 -> (back to head)

    print("\nProof the list is ACTUALLY circular -- walking 6 steps from head")
    print("(more steps than there are nodes) still lands on a valid node:")
    ptr = cll.head
    for step in range(6):
        print(f"  step {step}: {ptr.data}")
        ptr = ptr.next
