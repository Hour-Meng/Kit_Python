"""
UNIT 3 - Types of Linked Lists: Side-by-Side Comparison
============================================================
Covers the syllabus line "Types of linked list - single, circular,
double" directly, plus how all of them compare to a plain array
(tying back to Unit 2).
"""


# ---------------------------------------------------------------------
# Quick structural recap of each type (see the other files for full code)
# ---------------------------------------------------------------------
def describe_types():
    print("""
1. SINGLY LINKED LIST
   Each node: [data | next]
   Traversal: forward only
   Last node's .next = None

2. DOUBLY LINKED LIST
   Each node: [prev | data | next]
   Traversal: forward AND backward
   First node's .prev = None, last node's .next = None

3. CIRCULAR SINGLY LINKED LIST
   Each node: [data | next]
   Traversal: forward only, but LOOPS forever (no None)
   Last node's .next = head (not None)

4. CIRCULAR DOUBLY LINKED LIST
   Each node: [prev | data | next]
   Traversal: forward AND backward, loops forever both ways
   Last node's .next = head, first node's .prev = tail
""")


# ---------------------------------------------------------------------
# Demonstration: the SAME logical list, built four different ways
# ---------------------------------------------------------------------
class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None


def build_singly(values):
    head = None
    tail = None
    for v in values:
        node = SNode(v)
        if head is None:
            head = tail = node
        else:
            tail.next = node
            tail = node
    return head


def print_singly(head):
    ptr = head
    out = []
    while ptr:
        out.append(str(ptr.data))
        ptr = ptr.next
    print("Singly  :", " -> ".join(out), "-> None")


class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


def build_doubly(values):
    head = tail = None
    for v in values:
        node = DNode(v)
        if head is None:
            head = tail = node
        else:
            node.prev = tail
            tail.next = node
            tail = node
    return head


def print_doubly(head):
    ptr = head
    out = []
    while ptr:
        out.append(str(ptr.data))
        ptr = ptr.next
    print("Doubly  :", " <-> ".join(out), "<-> None")


def build_circular_singly(values):
    head = tail = None
    for v in values:
        node = SNode(v)
        if head is None:
            head = tail = node
            node.next = node
        else:
            tail.next = node
            node.next = head
            tail = node
    return head


def print_circular_singly(head):
    if head is None:
        print("Circular Singly: Empty")
        return
    ptr = head
    out = []
    while True:
        out.append(str(ptr.data))
        ptr = ptr.next
        if ptr is head:
            break
    print("Circ.Sng:", " -> ".join(out), "-> (loops to start)")


if __name__ == "__main__":
    describe_types()

    values = [10, 20, 30, 40]
    print(f"Building all four types from the same values {values}:\n")

    print_singly(build_singly(values))
    print_doubly(build_doubly(values))
    print_circular_singly(build_circular_singly(values))
    print("Circ.Dbl: (see circular_doubly_linked_list_complete.py -- same idea, both pointers)")

    print("""

COMPLEXITY COMPARISON -- Array vs each Linked List type
------------------------------------------------------------------------------------
Operation             Array        Singly LL   Doubly LL   Circular Singly  Circular Doubly
------------------------------------------------------------------------------------
Access by index         O(1)         O(n)        O(n)        O(n)             O(n)
Search by value          O(n)         O(n)        O(n)        O(n)             O(n)
Insert at beginning       O(n)         O(1)        O(1)        O(1)             O(1)
Insert at end              O(1)*        O(n)**      O(1)***     O(1)             O(1)
Delete at beginning          O(n)         O(1)        O(1)        O(1)             O(1)
Delete at end                  O(1)*        O(n)        O(1)***     O(n)             O(1)
Extra memory per element         none          1 pointer   2 pointers  1 pointer        2 pointers
------------------------------------------------------------------------------------
  *   O(1) amortized for a dynamic array (like Python's list)
  **  O(n) UNLESS you keep a separate tail pointer (then O(1))
  *** O(1) ONLY if you keep a tail pointer -- see insert_at_end.py vs.
      doubly_linked_list_complete.py, both of which DO keep one

WHEN TO CHOOSE WHICH
------------------------
Array              -> need fast random access by index, size roughly known
Singly Linked List -> frequent insert/delete at the FRONT, memory-efficient
Doubly Linked List -> need to walk BACKWARD, or O(1) delete at both ends
                      (e.g. browser history back/forward, undo/redo)
Circular Linked List -> data that naturally "wraps around" with no fixed
                      start/end (e.g. a music playlist on repeat, round-robin
                      CPU scheduling, a multiplayer game's turn order)
""")
