"""
UNIT 3 - Singly Linked List: Complete Reference Implementation
==================================================================
Combines and completes every method scattered across your class files
(get.py, set.py, append.py, insert_at_end.py, insertion_at_beginning.py)
into ONE class with every standard operation, plus the missing DELETE
operations and insert_at_position.

TWO FIXES FROM THE CLASS FILES:
  1. get.py and set.py both had:  "if ptr is Node: raise IndexError(...)"
     This compares ptr to the CLASS Node itself, which is never true --
     ptr is always either None or a Node INSTANCE, never the class.
     It should be "if ptr is None:". This bug never triggered in the
     class driver code (all indices used were in range), but WILL crash
     with a confusing AttributeError on an out-of-range index. Fixed
     below.
  2. append.py was left incomplete ("new_node = " with nothing after
     it -- a syntax error). append() is really just another name for
     insert_at_end(), so it's implemented properly below.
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

    def length(self):
        """Time Complexity: O(n) -- must walk every node to count them."""
        count = 0
        ptr = self.head
        while ptr is not None:
            count += 1
            ptr = ptr.next
        return count

    # ------------------------------------------------------------
    # INSERT operations
    # ------------------------------------------------------------
    def insert_at_beginning(self, data):
        """Time Complexity: O(1) -- no traversal needed."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        """Time Complexity: O(n) -- must walk to the last node."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        ptr = self.head
        while ptr.next:
            ptr = ptr.next
        ptr.next = new_node

    def append(self, data):
        """
        FIX for append.py: append() and insert_at_end() are the same
        operation under two different names -- just delegate to it.
        """
        self.insert_at_end(data)

    def insert_at_position(self, data, position):
        """
        Insert `data` so it lands at index `position` (0-indexed).

        Time Complexity: O(n) -- may need to walk up to n-1 nodes
        """
        if position == 0:
            self.insert_at_beginning(data)
            return

        new_node = Node(data)
        ptr = self.head
        for _ in range(position - 1):        # walk to node BEFORE target spot
            if ptr is None:
                raise IndexError("Position out of bounds")
            ptr = ptr.next

        if ptr is None:
            raise IndexError("Position out of bounds")

        new_node.next = ptr.next   # SAVE what comes after first
        ptr.next = new_node        # THEN rewire -- order matters here!

    # ------------------------------------------------------------
    # DELETE operations (missing from the uploaded files entirely)
    # ------------------------------------------------------------
    def delete_at_beginning(self):
        """Time Complexity: O(1)"""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        removed_data = self.head.data
        self.head = self.head.next
        return removed_data

    def delete_at_end(self):
        """Time Complexity: O(n) -- must walk to the second-to-last node."""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        if self.head.next is None:            # only one node
            removed_data = self.head.data
            self.head = None
            return removed_data
        ptr = self.head
        while ptr.next.next:                  # stop at SECOND-to-last node
            ptr = ptr.next
        removed_data = ptr.next.data
        ptr.next = None
        return removed_data

    def delete_by_value(self, value):
        """
        Time Complexity: O(n)
        Returns True if a node was removed, False if the value wasn't found.
        """
        if self.head is None:
            return False

        if self.head.data == value:            # special case: value is at head
            self.head = self.head.next
            return True

        previous = self.head
        current = self.head.next
        while current is not None:
            if current.data == value:
                previous.next = current.next   # skip over the deleted node
                return True
            previous = current
            current = current.next
        return False

    def delete_at_position(self, position):
        """Time Complexity: O(n)"""
        if self.head is None:
            raise IndexError("Cannot delete from an empty list")
        if position == 0:
            return self.delete_at_beginning()

        ptr = self.head
        for _ in range(position - 1):
            if ptr is None or ptr.next is None:
                raise IndexError("Position out of bounds")
            ptr = ptr.next

        if ptr.next is None:
            raise IndexError("Position out of bounds")

        removed_data = ptr.next.data
        ptr.next = ptr.next.next
        return removed_data

    # ------------------------------------------------------------
    # GET / SET (bug fixed: "ptr is Node" -> "ptr is None")
    # ------------------------------------------------------------
    def get(self, index):
        """Time Complexity: O(n)"""
        ptr = self.head
        for _ in range(index):
            if ptr is None:
                raise IndexError("Index out of bounds")
            ptr = ptr.next
        if ptr is None:                        # FIXED (was "if ptr is Node")
            raise IndexError("Index out of bounds")
        return ptr.data

    def set(self, index, data):
        """Time Complexity: O(n)"""
        ptr = self.head
        for _ in range(index):
            if ptr is None:
                raise IndexError("Index out of bounds")
            ptr = ptr.next
        if ptr is None:                        # FIXED (was "if ptr is Node")
            raise IndexError("Index out of bounds")
        ptr.data = data

    # ------------------------------------------------------------
    # SEARCH and DISPLAY
    # ------------------------------------------------------------
    def search(self, value):
        """Time Complexity: O(n). Returns the index, or -1 if not found."""
        ptr = self.head
        position = 0
        while ptr is not None:
            if ptr.data == value:
                return position
            ptr = ptr.next
            position += 1
        return -1

    def display(self):
        ptr = self.head
        elements = []
        while ptr:
            elements.append(str(ptr.data))
            ptr = ptr.next
        print(' -> '.join(elements) + ' -> None' if elements else 'Empty list')


# ------------------------------------------------------------
# DEMO / TEST -- every operation, exercised end to end
# ------------------------------------------------------------
if __name__ == "__main__":
    ll = LinkedList()

    print("Building the list with insert_at_end / append / insert_at_beginning:")
    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.append(30)                       # append() now works (was broken before)
    ll.insert_at_beginning(5)
    ll.display()                        # 5 -> 10 -> 20 -> 30 -> None

    print("\ninsert_at_position(15, 2):")
    ll.insert_at_position(15, 2)
    ll.display()                        # 5 -> 10 -> 15 -> 20 -> 30 -> None

    print("\nget(2) ->", ll.get(2))     # 15
    ll.set(2, 999)
    print("after set(2, 999):")
    ll.display()                        # 5 -> 10 -> 999 -> 20 -> 30 -> None

    print("\nsearch(20) ->", ll.search(20))   # index 3
    print("search(777) ->", ll.search(777))  # -1, not found

    print("\ndelete_by_value(999):", ll.delete_by_value(999))
    ll.display()                        # 5 -> 10 -> 20 -> 30 -> None

    print("\ndelete_at_beginning() ->", ll.delete_at_beginning())   # 5
    ll.display()                        # 10 -> 20 -> 30 -> None

    print("\ndelete_at_end() ->", ll.delete_at_end())               # 30
    ll.display()                        # 10 -> 20 -> None

    print("\nlength() ->", ll.length())     # 2
    print("is_empty() ->", ll.is_empty())   # False

    print("\n--- Demonstrating the get.py / set.py bug fix ---")
    try:
        ll.get(50)         # index way out of range
    except IndexError as e:
        print(f"Correctly raised IndexError: {e}")
        print("(the ORIGINAL get.py would have crashed with a confusing")
        print(" AttributeError: 'NoneType' object has no attribute 'data' instead)")
