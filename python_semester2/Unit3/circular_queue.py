"""
UNIT 4 - Circular Queue: Dedicated Deep-Dive
=================================================
queue_all_implementations.py already includes a QueueCircularArray
class -- this file focuses ONLY on circular queues, with a full trace
table, so you have a standalone reference for exam questions that
specifically ask about circular queues.
"""


class CircularQueue:
    """
    Time Complexity : O(1) for enqueue AND dequeue -- no shifting ever
    Space Complexity: O(capacity)
    """
    def __init__(self, capacity):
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
            print("Queue Overflow!")
            return
        self.rear = (self.rear + 1) % self.capacity   # THE key trick
        self.queue[self.rear] = data
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow!")
            return None
        removed = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity  # THE key trick
        self.count -= 1
        return removed

    def display(self):
        if self.is_empty():
            print("  [empty]")
            return
        result = []
        i = self.front
        for _ in range(self.count):
            result.append(self.queue[i])
            i = (i + 1) % self.capacity
        print(" ", result, f" (front={self.front}, rear={self.rear})")


def demo_with_trace():
    """
    Capacity = 4. Sequence: enqueue(10), enqueue(20), dequeue(),
    enqueue(30), enqueue(40), enqueue(50) <- this LAST one demonstrates
    the wrap-around actually happening (rear goes from 3 back to 0).
    """
    cq = CircularQueue(4)

    steps = [
        ("enqueue(10)", lambda: cq.enqueue(10)),
        ("enqueue(20)", lambda: cq.enqueue(20)),
        ("enqueue(30)", lambda: cq.enqueue(30)),
        ("enqueue(40)", lambda: cq.enqueue(40)),   # queue is now FULL (capacity 4)
        ("dequeue()",   lambda: cq.dequeue()),      # frees up index 0
        ("enqueue(50)", lambda: cq.enqueue(50)),   # WRAPS AROUND to reuse index 0
    ]

    print(f"{'Step':<15}{'front':<8}{'rear':<8}{'Queue Contents'}")
    for label, action in steps:
        action()
        state = []
        i = cq.front
        for _ in range(cq.count):
            state.append(cq.queue[i])
            i = (i + 1) % cq.capacity
        print(f"{label:<15}{cq.front:<8}{cq.rear:<8}{state}")


if __name__ == "__main__":
    print("Trace table -- watch 'rear' wrap from 3 back to 0:\n")
    demo_with_trace()

    print("""

WHY THIS MATTERS
--------------------
Without wrap-around (a plain/linear queue), once rear reaches
capacity-1, enqueue() reports "full" even if dequeue()s freed up
space at the front -- that space is permanently wasted.

The circular queue reuses that freed space by wrapping rear (and
front) back to index 0 using the modulo operator:

    rear  = (rear + 1)  % capacity
    front = (front + 1) % capacity

This is exactly what happened at 'enqueue(50)' above: index 0 had
been freed by the earlier dequeue(), and rear wrapped around to
reuse it instead of reporting overflow.
""")
