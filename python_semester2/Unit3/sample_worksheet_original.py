"""
DSA - Unit III: Linked List
Classroom Activity: Insert at Position & Delete by Value
--------------------------------------------------------
Work in pairs. Fill in the two methods marked TODO below:
    1. insert_at_position(self, data, position)
    2. delete_by_value(self, value)

Everything else (Node, insert_at_beginning, insert_at_end,
search, display) is already implemented and working, so you
can test your new methods against a real list.

BEFORE you run your code: trace it on the whiteboard.
Draw a box for each node (data | next) and draw arrows for
the next pointers. Walk through your method line by line and
redraw the arrows as they change. This is how you catch bugs
like overwriting a pointer before you've saved what it pointed to.
"""


class Node:
    def __init__(self, data):
        self.data = data   # the value stored in this node
        self.next = None   # reference to the next node; None = no next node yet


class LinkedList:
    def __init__(self):
        self.head = None   # empty list initially

    def is_empty(self):
        return self.head is None

    # ------------------------------------------------------------
    # ALREADY IMPLEMENTED - use these as a reference / building blocks
    # ------------------------------------------------------------

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head   # new node points to old first node
        self.head = new_node        # head now points to new node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:   # walk until last node
            current = current.next
        current.next = new_node           # attach new node after last

    def search(self, value):
        current = self.head
        position = 0
        while current is not None:
            if current.data == value:
                return position
            current = current.next
            position += 1
        return -1   # not found

    def display(self):
        current = self.head
        elements = []
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        print(' -> '.join(elements) if elements else 'Empty list')

    # ------------------------------------------------------------
    # TODO 1: INSERT AT A GIVEN POSITION (0-indexed)
    # ------------------------------------------------------------
    # Concept: walk to the node just BEFORE the target position, then
    # rewire two references - the new node's next, and the previous
    # node's next.
    #
    # Hints:
    #   - What should happen if position == 0? (You already have a
    #     method for that.)
    #   - You need to stop walking one node BEFORE the target position,
    #     not at it. How many steps is that from head?
    #   - What are the two lines that do the actual rewiring, and what
    #     order must they happen in?
    #
    # Example:
    #   ll.display()                    # 5 -> 10 -> 20 -> 30
    #   ll.insert_at_position(15, 2)
    #   ll.display()                    # 5 -> 10 -> 15 -> 20 -> 30

    def insert_at_position(self, data, position):
        # TODO: implement this method
        pass

    # ------------------------------------------------------------
    # TODO 2: DELETE BY VALUE
    # ------------------------------------------------------------
    # Concept: find the node holding the value, then make its
    # predecessor skip over it by pointing directly to its successor.
    #
    # Hints:
    #   - What's the special case if the value is in the very first
    #     node (self.head)? You don't have a "predecessor" for that one.
    #   - For every other case, you need TWO pointers moving together:
    #     one for the "previous" node and one for the "current" node.
    #   - What line makes the predecessor "skip over" the deleted node?
    #   - What should the method return if the value isn't found at all?
    #
    # Example:
    #   ll.display()                    # 5 -> 10 -> 15 -> 20 -> 30
    #   ll.delete_by_value(15)
    #   ll.display()                    # 5 -> 10 -> 20 -> 30

    def delete_by_value(self, value):
        # TODO: implement this method
        pass


# ------------------------------------------------------------
# TEST YOUR CODE HERE
# Run this file after filling in the two methods above.
# Expected output is shown in the comments.
# ------------------------------------------------------------
if __name__ == "__main__":
    ll = LinkedList()
    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)
    ll.insert_at_beginning(5)

    ll.insert_at_position(15, 2)
    ll.display()                     # Expected: 5 -> 10 -> 15 -> 20 -> 30

    ll.delete_by_value(15)
    ll.display()                     # Expected: 5 -> 10 -> 20 -> 30

    print(ll.search(20))             # Expected: 2
