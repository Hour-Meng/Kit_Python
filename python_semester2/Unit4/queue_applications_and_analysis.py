"""
UNIT 4 - Queue Applications and Algorithm Analysis
=======================================================
Four real, runnable Queue applications, plus the full complexity
analysis (matches the pattern from stack_applications_and_analysis.py).
"""

from collections import deque


# =======================================================================
# APPLICATION 1: CPU Scheduling (Round Robin)
# =======================================================================
def demo_round_robin_scheduling():
    """
    The OS keeps waiting processes in a queue. Each process gets a
    fixed time slice; if it's not done, it goes to the BACK of the
    queue (re-enqueued) to wait its turn again.
    """
    print("APPLICATION 1: Round-Robin CPU Scheduling")
    processes = deque([("P1", 5), ("P2", 3), ("P3", 4)])   # (name, time_needed)
    time_slice = 2

    while processes:
        name, remaining = processes.popleft()
        run_time = min(time_slice, remaining)
        remaining -= run_time
        print(f"  Running {name} for {run_time}s (remaining: {remaining}s)")
        if remaining > 0:
            processes.append((name, remaining))   # not done -> back of the queue
        else:
            print(f"  {name} finished!")
    print()


# =======================================================================
# APPLICATION 2: Printer Spooling
# =======================================================================
def demo_printer_queue():
    """Documents print in the EXACT order they were sent -- pure FIFO."""
    print("APPLICATION 2: Printer Spooling")
    print_queue = deque()
    for doc in ["Report.pdf", "Photo.jpg", "Invoice.docx"]:
        print_queue.append(doc)
        print(f"  Queued: {doc}")

    print("  --- Printer starts working ---")
    while print_queue:
        doc = print_queue.popleft()
        print(f"  Printing: {doc}")
    print()


# =======================================================================
# APPLICATION 3: Breadth-First Search (level-by-level graph traversal)
# =======================================================================
def demo_bfs():
    """
    Unlike Stack-based DFS (which dives deep first), a Queue-based BFS
    explores level by level -- useful for shortest-path problems.
    """
    print("APPLICATION 3: Breadth-First Search using a Queue")
    graph = {
        "Start": ["A", "B"],
        "A": ["C"],
        "B": ["D"],
        "C": ["Exit"],
        "D": ["Exit"],
        "Exit": [],
    }

    q = deque(["Start"])
    visited = {"Start"}
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                q.append(neighbour)
    print("  BFS visiting order:", order)
    print("  Compare to DFS in stack_applications_and_analysis.py --")
    print("  same graph, different order, because Queue explores breadth-first")
    print("  while Stack explores depth-first.")
    print()


# =======================================================================
# APPLICATION 4: Data Buffering (keystroke buffer)
# =======================================================================
def demo_keystroke_buffer():
    """
    Keys typed faster than they can be processed get buffered in a
    queue, so nothing is lost and everything is processed IN ORDER.
    """
    print("APPLICATION 4: Keystroke Buffering")
    buffer = deque()
    typed = "HELLO"
    for ch in typed:
        buffer.append(ch)
        print(f"  Key pressed: '{ch}'  (buffer: {list(buffer)})")

    print("  --- Processing buffered keystrokes ---")
    processed = ""
    while buffer:
        ch = buffer.popleft()
        processed += ch
        print(f"  Processed: '{ch}'  (so far: '{processed}')")
    print()


if __name__ == "__main__":
    demo_round_robin_scheduling()
    demo_printer_queue()
    demo_bfs()
    demo_keystroke_buffer()

    print("""
ALGORITHM ANALYSIS -- Queue Operations
-------------------------------------------------------------------------
Operation      Simple Array     Circular Array     deque         Linked List
-------------------------------------------------------------------------
enqueue           O(1)             O(1)               O(1)          O(1)
dequeue            O(n)  (shift)     O(1)               O(1)          O(1)
peek/front           O(1)             O(1)               O(1)          O(1)
Space                  O(capacity)      O(capacity)        O(n)          O(n) + pointer
-------------------------------------------------------------------------

WHY SIMPLE ARRAY DEQUEUE IS O(n): removing from the front leaves a
gap at index 0 -- every remaining element must shift left to close it.

WHY CIRCULAR ARRAY FIXES THIS: front and rear both wrap around using
% capacity, so no shifting is ever needed -- freed front slots get
reused automatically as the rear wraps back around.
""")
