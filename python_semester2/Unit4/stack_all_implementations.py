"""
UNIT 4 - Stack: All Implementation Methods
==============================================
Your stack.py already had SIX different implementations of a Stack --
but five of them (array module, plain list, deque, linked list,
LifoQueue) were sitting inside a big triple-quoted STRING at the
bottom of the file, which means Python treats the whole block as one
unused string literal and NEVER ACTUALLY RUNS any of that code.

This file ACTIVATES all six as real, runnable, tested classes, side
by side, so you can compare them directly.
"""

import array
from collections import deque
import queue as queue_module


# =======================================================================
# METHOD 1: Fixed-capacity array (your original active version)
# =======================================================================
class StackFixedArray:
    """
    Time Complexity : O(1) for push/pop, O(n) for pop_value
    Space Complexity: O(capacity) -- allocated up front, can Overflow
    """
    def __init__(self, capacity=0):
        self.capacity = capacity
        self.stack = [None] * self.capacity
        self.top = -1

    def is_full(self):
        return self.top == self.capacity - 1

    def is_empty(self):
        return self.top == -1

    def push(self, data):
        if self.is_full():
            print("StackOverflow!")
            return
        self.top += 1
        self.stack[self.top] = data

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        removed = self.stack[self.top]
        self.stack[self.top] = None
        self.top -= 1
        return removed

    def pop_value(self, value):
        """Removes a SPECIFIC value anywhere in the stack, not just the top."""
        if self.is_empty():
            return None
        current = self.get_current_stack()
        if value not in current:
            return None
        index = current.index(value)
        for i in range(index, self.top):
            self.stack[i] = self.stack[i + 1]
        self.stack[self.top] = None
        self.top -= 1
        return value

    def get_current_stack(self):
        return self.stack[:self.top + 1]


# =======================================================================
# METHOD 2: The 'array' module -- same-type-only, more memory-efficient
# =======================================================================
class StackArrayModule:
    """
    The array module stores elements of the SAME type only (unlike list).
    typecode 'i' = signed int, 'f' = float, 'd' = double, etc.

    Time Complexity : O(1) push/pop, O(n) pop_value
    Space Complexity: O(n), but more compact than a Python list of ints
    """
    def __init__(self, typecode='i'):
        self.stack = array.array(typecode)

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        return self.stack.pop()

    def pop_value(self, value):
        if self.is_empty() or value not in self.stack:
            return None
        self.stack.remove(value)
        return value

    def get_current_stack(self):
        return self.stack.tolist()


# =======================================================================
# METHOD 3: Plain Python list -- the idiomatic, dynamic-size way
# =======================================================================
class StackList:
    """
    No fixed capacity needed -- list grows/shrinks automatically.
    append() = push, pop() = pop -> both operate on the END, O(1).

    Time Complexity : O(1) amortized push/pop, O(n) pop_value
    Space Complexity: O(n)
    """
    def __init__(self):
        self.stack = []

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        return self.stack.pop()

    def pop_value(self, value):
        if self.is_empty() or value not in self.stack:
            return None
        self.stack.remove(value)
        return value

    def peek(self):
        return self.stack[-1] if not self.is_empty() else None

    def get_current_stack(self):
        return self.stack


# =======================================================================
# METHOD 4: collections.deque -- Python's OFFICIALLY RECOMMENDED stack
# =======================================================================
class StackDeque:
    """
    deque = "double-ended queue" -- add/remove from BOTH ends in O(1).
    Faster and thread-safe compared to a plain list for large stacks.

    Time Complexity : O(1) push/pop, O(n) pop_value
    Space Complexity: O(n)
    """
    def __init__(self):
        self.stack = deque()

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        self.stack.append(data)      # add to the right end (top)

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        return self.stack.pop()      # remove from the right end (top)

    def pop_value(self, value):
        if self.is_empty() or value not in self.stack:
            return None
        self.stack.remove(value)
        return value

    def peek(self):
        return self.stack[-1] if not self.is_empty() else None

    def get_current_stack(self):
        return list(self.stack)


# =======================================================================
# METHOD 5: Linked List -- no array at all, built from Node objects
# =======================================================================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class StackLinkedList:
    """
    push/pop happen at the HEAD -- O(1), no shifting, no fixed capacity.

    Time Complexity : O(1) push/pop, O(n) pop_value
    Space Complexity: O(n), plus one pointer per node
    """
    def __init__(self):
        self.top_node = None

    def is_empty(self):
        return self.top_node is None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top_node
        self.top_node = new_node

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        removed = self.top_node.data
        self.top_node = self.top_node.next
        return removed

    def pop_value(self, value):
        if self.is_empty():
            return None
        current = self.top_node
        prev = None
        while current and current.data != value:
            prev = current
            current = current.next
        if current is None:
            return None
        if prev is None:
            self.top_node = current.next
        else:
            prev.next = current.next
        return value

    def get_current_stack(self):
        result = []
        temp = self.top_node
        while temp:
            result.append(temp.data)
            temp = temp.next
        return result   # top is the FIRST element in this list


# =======================================================================
# METHOD 6: queue.LifoQueue -- a ready-made, thread-safe Stack class
# =======================================================================
class StackLifoQueue:
    """
    Python's 'queue' module provides LifoQueue -> a built-in Stack.
    Commonly used in multi-threaded programs (producer-consumer, etc.)

    Time Complexity : O(1) push/pop
    Space Complexity: O(capacity) if capacity is set, else O(n)
    """
    def __init__(self, capacity=0):
        self.stack = queue_module.LifoQueue(maxsize=capacity)   # 0 = unlimited

    def is_empty(self):
        return self.stack.empty()

    def is_full(self):
        return self.stack.full()

    def push(self, data):
        if self.is_full():
            print("StackOverflow!")
            return
        self.stack.put(data)

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        return self.stack.get()

    def get_current_stack(self):
        return list(self.stack.queue)   # internal access, for display only


# =======================================================================
# DEMO: same operations, all six methods, side by side
# =======================================================================
if __name__ == "__main__":
    implementations = [
        ("1. Fixed-capacity array", StackFixedArray(capacity=5)),
        ("2. array module",         StackArrayModule(typecode='i')),
        ("3. Plain list",           StackList()),
        ("4. collections.deque",    StackDeque()),
        ("5. Linked list",          StackLinkedList()),
        ("6. queue.LifoQueue",      StackLifoQueue(capacity=5)),
    ]

    for name, stack in implementations:
        print(f"--- {name} ---")
        for value in [5, 10, 15, 20, 4]:
            stack.push(value)
        print("  After 5 pushes:", stack.get_current_stack())
        print("  pop() ->", stack.pop())
        print("  After pop:      ", stack.get_current_stack())
        if hasattr(stack, "pop_value"):
            stack.pop_value(10)
            print("  After pop_value(10):", stack.get_current_stack())
        print()

    print("""
WHICH ONE SHOULD YOU ACTUALLY USE?
-------------------------------------
Plain list / collections.deque  -> use these in real Python code.
                                    deque is the OFFICIAL recommendation
                                    for large/frequent stack operations.
Fixed-capacity array             -> use this for EXAM ANSWERS, since it
                                    shows you understand overflow/underflow
                                    and manual index management.
Linked list                       -> use this to demonstrate a stack with
                                    NO array at all -- common exam question.
array module / LifoQueue           -> good to know exist, rarely the
                                    first choice in practice.
""")
