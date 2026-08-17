"""
UNIT 4 - Stack vs Queue: CORRECTED Comparison
=================================================
FIX FOR stack_queue_diff_original.py:

    Your original "stack" demo did this:
        x = stack.pop(0)
        y = stack.pop(0)

    stack.pop(0) removes from INDEX 0 -- the FRONT of the list, not
    the back. That means the original demo actually removed items in
    the order they were ADDED (5 first, then -1) -- which is FIFO
    (queue) behavior, not LIFO (stack) behavior! It defeats the whole
    point of a stack-vs-queue comparison.

    A real stack must pop from the END: stack.pop()  (equivalent to
    stack.pop(-1)). This file shows the CORRECTED version, run right
    next to a clean queue demo so the LIFO vs FIFO difference is
    actually visible.
"""

from collections import deque


# =======================================================================
# PART 1: STACK -- LIFO (Last In, First Out) -- pop from the END
# =======================================================================
def demo_stack_correct():
    print("STACK (LIFO) -- using a plain list, popping from the END")
    stack = []

    stack.append(5)
    stack.append(-1)
    stack.append("name")
    stack.append("a")
    print("  Stack after pushes:", stack)

    x = stack.pop()          # CORRECTED: pop() removes from the END
    y = stack.pop()          # CORRECTED: pop() removes from the END
    print(f"  First pop  -> {x!r}   (this was the LAST thing pushed)")
    print(f"  Second pop -> {y!r}   (this was the SECOND-to-last thing pushed)")
    print("  Stack after pops:", stack)
    print()


# =======================================================================
# PART 2: QUEUE -- FIFO (First In, First Out) -- always popleft()
# =======================================================================
def demo_queue_correct():
    print("QUEUE (FIFO) -- using deque, removing from the FRONT only")
    queue = deque()

    queue.append(5)
    queue.append(-1)
    queue.append("name")
    queue.append("a")
    print("  Queue after enqueues:", list(queue))

    x = queue.popleft()      # CORRECTED: always popleft() for a queue
    y = queue.popleft()      # CORRECTED: always popleft() for a queue
    print(f"  First dequeue  -> {x!r}   (this was the FIRST thing enqueued)")
    print(f"  Second dequeue -> {y!r}   (this was the SECOND thing enqueued)")
    print("  Queue after dequeues:", list(queue))
    print()


# =======================================================================
# BONUS: deque is flexible -- it CAN act as either, depending on which
# end you choose. This is worth understanding, but don't mix ends
# within ONE demo like the original file did, or it stops teaching
# either concept clearly.
# =======================================================================
def demo_deque_flexibility():
    print("BONUS: deque can be used as EITHER a Stack OR a Queue")
    data = [5, -1, "name", "a"]

    as_stack = deque(data)
    print("  As a STACK (append + pop, both from the right):")
    print("   ", as_stack.pop(), "then", as_stack.pop(), " <- LIFO order")

    as_queue = deque(data)
    print("  As a QUEUE (append right + popleft, opposite ends):")
    print("   ", as_queue.popleft(), "then", as_queue.popleft(), " <- FIFO order")
    print()


if __name__ == "__main__":
    demo_stack_correct()
    demo_queue_correct()
    demo_deque_flexibility()

    print("""
THE ONE RULE TO REMEMBER
----------------------------
Stack (LIFO): push and pop happen at the SAME end.
    list:  append()  +  pop()       (both act on the END)

Queue (FIFO): enqueue and dequeue happen at OPPOSITE ends.
    deque: append()  +  popleft()   (right end in, left end out)

If you ever see pop(0) used to simulate a "stack" -- that's a bug.
pop(0) removes from the FRONT, which is queue behavior, not stack
behavior, no matter what the variable is named.
""")
