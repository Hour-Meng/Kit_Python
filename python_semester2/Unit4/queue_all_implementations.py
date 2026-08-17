"""
UNIT 4 - Queue: All Implementation Methods
===============================================
Your queue.py was uploaded empty, so this file builds out Queue from
scratch, matching the SAME "multiple implementation methods" style
you used in stack.py: fixed-capacity array, circular array, plain
list, deque (idiomatic), and linked list.

RECALL: Queue = FIFO (First In, First Out). Insert at the REAR
(enqueue), remove from the FRONT (dequeue) -- the opposite ends,
unlike a Stack which uses the same end for both.
"""

from collections import deque


# =======================================================================
# METHOD 1: Fixed-capacity array (SIMPLE, but wastes space over time)
# =======================================================================
class QueueFixedArray:
    """
    Time Complexity : O(1) enqueue, O(n) dequeue (must SHIFT every
                       remaining element left)
    Space Complexity: O(capacity)

    THE PROBLEM: after several enqueue/dequeue cycles, the front slots
    become permanently unusable (rear only ever moves forward) unless
    you shift on every dequeue, which is slow. See circular_queue.py
    in the CircularAndPriorityQueue folder for the fix.
    """
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.count = 0

    def is_full(self):
        return self.count == self.capacity

    def is_empty(self):
        return self.count == 0

    def enqueue(self, data):
        if self.is_full():
            print("QueueOverflow!")
            return
        self.rear += 1
        self.queue[self.rear] = data
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            print("QueueUnderflow! The queue is empty.")
            return None
        removed = self.queue[self.front]
        for i in range(self.front, self.rear):
            self.queue[i] = self.queue[i + 1]     # shift everything left
        self.queue[self.rear] = None
        self.rear -= 1
        self.count -= 1
        return removed

    def get_current_queue(self):
        return self.queue[:self.count]


# =======================================================================
# METHOD 2: Plain Python list (works, but dequeue is O(n) -- AVOID for real use)
# =======================================================================
class QueueList:
    """
    WARNING: list.pop(0) is O(n) because every remaining element must
    shift left in memory. Fine for teaching, BAD for production code
    with large queues -- see METHOD 4 (deque) for the fast version.

    Time Complexity : O(1) enqueue, O(n) dequeue
    Space Complexity: O(n)
    """
    def __init__(self):
        self.queue = []

    def is_empty(self):
        return len(self.queue) == 0

    def enqueue(self, data):
        self.queue.append(data)         # add to the rear (end)

    def dequeue(self):
        if self.is_empty():
            print("QueueUnderflow! The queue is empty.")
            return None
        return self.queue.pop(0)        # remove from the front -- O(n)!

    def get_current_queue(self):
        return self.queue


# =======================================================================
# METHOD 3: Circular array (fixes METHOD 1's wasted-space problem)
# =======================================================================
class QueueCircularArray:
    """
    Wraps the rear (and front) back to index 0 using the modulo
    operator, reusing freed space instead of shifting elements.

    Time Complexity : O(1) enqueue AND O(1) dequeue -- no shifting!
    Space Complexity: O(capacity)
    """
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.count = 0

    def is_full(self):
        return self.count == self.capacity

    def is_empty(self):
        return self.count == 0

    def enqueue(self, data):
        if self.is_full():
            print("QueueOverflow!")
            return
        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = data
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            print("QueueUnderflow! The queue is empty.")
            return None
        removed = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.count -= 1
        return removed

    def get_current_queue(self):
        result = []
        i = self.front
        for _ in range(self.count):
            result.append(self.queue[i])
            i = (i + 1) % self.capacity
        return result


# =======================================================================
# METHOD 4: collections.deque -- the OFFICIALLY RECOMMENDED Python queue
# =======================================================================
class QueueDeque:
    """
    popleft() is O(1) for a deque (it's a doubly linked list of
    blocks internally) -- unlike list.pop(0), which is O(n).

    Time Complexity : O(1) enqueue AND O(1) dequeue
    Space Complexity: O(n)
    """
    def __init__(self):
        self.queue = deque()

    def is_empty(self):
        return len(self.queue) == 0

    def enqueue(self, data):
        self.queue.append(data)         # add to the rear (right end)

    def dequeue(self):
        if self.is_empty():
            print("QueueUnderflow! The queue is empty.")
            return None
        return self.queue.popleft()     # remove from the front (left end) -- O(1)

    def get_current_queue(self):
        return list(self.queue)


# =======================================================================
# METHOD 5: Linked List -- front/rear pointers, no array at all
# =======================================================================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class QueueLinkedList:
    """
    front points to the head, rear points to the tail -- no size limit.

    Time Complexity : O(1) enqueue AND O(1) dequeue
    Space Complexity: O(n) + one pointer per node
    """
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:                 # empty queue
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            print("QueueUnderflow! The queue is empty.")
            return None
        removed = self.front.data
        self.front = self.front.next
        if self.front is None:                # queue became empty
            self.rear = None
        return removed

    def get_current_queue(self):
        result = []
        current = self.front
        while current:
            result.append(current.data)
            current = current.next
        return result


# =======================================================================
# DEMO: same operations, all five methods, side by side
# =======================================================================
if __name__ == "__main__":
    implementations = [
        ("1. Fixed-capacity array", QueueFixedArray(capacity=5)),
        ("2. Plain list",            QueueList()),
        ("3. Circular array",         QueueCircularArray(capacity=5)),
        ("4. collections.deque",       QueueDeque()),
        ("5. Linked list",               QueueLinkedList()),
    ]

    for name, q in implementations:
        print(f"--- {name} ---")
        for value in [5, 10, 15, 20, 4]:
            q.enqueue(value)
        print("  After 5 enqueues:", q.get_current_queue())
        print("  dequeue() ->", q.dequeue())
        print("  After dequeue:   ", q.get_current_queue())
        q.enqueue(99)
        print("  After enqueue(99):", q.get_current_queue())
        print()

    print("""
WHICH ONE SHOULD YOU ACTUALLY USE?
-------------------------------------
collections.deque   -> use this in real Python code. popleft() is O(1),
                        unlike list.pop(0) which is O(n).
Circular array        -> use this for EXAM ANSWERS demonstrating you
                        understand WHY plain arrays waste space and
                        how the modulo trick fixes it.
Linked list             -> use this to show a queue with no array and
                        no fixed capacity at all.
Fixed-capacity array      -> teaching only -- shows the PROBLEM that
                        circular queues exist to solve.
Plain list                  -> AVOID for real dequeue-heavy code -- O(n)
                        per dequeue will be slow at scale.
""")
