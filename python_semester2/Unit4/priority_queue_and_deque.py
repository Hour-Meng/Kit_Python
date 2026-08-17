"""
UNIT 4 - Priority Queue and Deque
=====================================
Two variations on the basic Queue that round out the "Types and
explanations - Stack and queue" syllabus line.

PRIORITY QUEUE: dequeue() always removes the HIGHEST-priority element,
                 regardless of arrival order (not plain FIFO anymore).

DEQUE (Double-Ended Queue): insertion and removal allowed at BOTH ends.
"""

from collections import deque
import heapq


# =======================================================================
# PRIORITY QUEUE -- METHOD 1: simple sorted list (easy to understand)
# =======================================================================
class PriorityQueueSimple:
    """
    Keeps the list sorted by priority on every insert.

    Time Complexity : O(n) insert (must find the right sorted position),
                       O(1) removal (highest priority is always at the end)
    Space Complexity: O(n)
    """
    def __init__(self):
        self.items = []          # list of (priority, data) tuples

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, data, priority):
        self.items.append((priority, data))
        self.items.sort(key=lambda x: x[0], reverse=True)   # highest urgency (lowest number) ends up LAST

    def dequeue(self):
        if self.is_empty():
            print("Priority Queue is empty!")
            return None
        return self.items.pop()[1]              # pop() removes the LAST item = most urgent (lowest number)

    def display(self):
        return [(data, priority) for priority, data in self.items]


# =======================================================================
# PRIORITY QUEUE -- METHOD 2: heapq (Python's built-in, efficient way)
# =======================================================================
class PriorityQueueHeap:
    """
    Uses a binary heap (studied further in Unit 5) for O(log n)
    insertion and removal instead of Method 1's O(n) insertion.

    Time Complexity : O(log n) enqueue AND dequeue
    Space Complexity: O(n)
    """
    def __init__(self):
        self.heap = []
        self._counter = 0        # tie-breaker so equal priorities don't crash heapq

    def is_empty(self):
        return len(self.heap) == 0

    def enqueue(self, data, priority):
        heapq.heappush(self.heap, (priority, self._counter, data))
        self._counter += 1

    def dequeue(self):
        if self.is_empty():
            print("Priority Queue is empty!")
            return None
        return heapq.heappop(self.heap)[2]       # lowest priority number = highest priority

    def display(self):
        return [(data, priority) for priority, _, data in sorted(self.heap)]


def demo_priority_queue():
    print("PRIORITY QUEUE: Hospital Emergency Room")
    print("(lower number = more urgent = served first)\n")

    pq = PriorityQueueSimple()
    patients = [("Broken arm", 3), ("Common cold", 5), ("Heart attack", 1), ("Fever", 4)]
    for name, urgency in patients:
        pq.enqueue(name, urgency)
        print(f"  Checked in: {name} (priority {urgency})")

    print("\n  Treatment order:")
    while not pq.is_empty():
        print("   ->", pq.dequeue())
    print()


# =======================================================================
# DEQUE -- Double-Ended Queue
# =======================================================================
class Deque:
    """
    A wrapper demonstrating all four deque operations explicitly.
    (Python's own collections.deque already supports all of these --
    this class just names them clearly for the syllabus definitions.)

    Time Complexity : O(1) for ALL four operations
    Space Complexity: O(n)
    """
    def __init__(self):
        self.items = deque()

    def is_empty(self):
        return len(self.items) == 0

    def add_front(self, data):
        self.items.appendleft(data)

    def add_rear(self, data):
        self.items.append(data)

    def remove_front(self):
        if self.is_empty():
            print("Deque is empty!")
            return None
        return self.items.popleft()

    def remove_rear(self):
        if self.is_empty():
            print("Deque is empty!")
            return None
        return self.items.pop()

    def display(self):
        return list(self.items)


def demo_deque():
    print("DEQUE: usable as EITHER a Stack or a Queue (or both at once)")
    dq = Deque()

    dq.add_rear(10)
    dq.add_rear(20)
    dq.add_front(5)
    print("  After add_rear(10), add_rear(20), add_front(5):", dq.display())

    print("  remove_front() ->", dq.remove_front())
    print("  remove_rear()  ->", dq.remove_rear())
    print("  Final deque:", dq.display())

    print("""
  A deque used ONLY with add_rear/remove_rear behaves like a STACK.
  A deque used with add_rear/remove_front behaves like a QUEUE.
  Python's own collections.deque supports all four operations natively
  in O(1), which is why it's the recommended base for both.
""")


if __name__ == "__main__":
    demo_priority_queue()
    demo_deque()

    print("""
COMPLEXITY SUMMARY
----------------------------------------------------------------
Structure                    Insert          Remove
----------------------------------------------------------------
Priority Queue (sorted list)   O(n)            O(1)
Priority Queue (heap)            O(log n)        O(log n)
Deque                              O(1) either end  O(1) either end
----------------------------------------------------------------

WHEN TO USE WHICH
---------------------
Priority Queue -> task scheduling by urgency, Dijkstra's algorithm,
                  hospital triage, printer jobs with priority levels
Deque           -> sliding window problems, browser history (back
                  AND forward), palindrome checking, undo/redo
""")
