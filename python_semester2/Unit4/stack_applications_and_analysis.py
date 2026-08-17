"""
UNIT 4 - Stack Applications and Algorithm Analysis
=======================================================
Extends the "Undo history" reuse example from your stack.py with three
more classic Stack applications, plus the full complexity analysis.
"""

from collections import deque


# =======================================================================
# APPLICATION 1: Undo/Redo (same idea as your "REUSE 3" example)
# =======================================================================
def demo_undo_redo():
    print("APPLICATION 1: Undo / Redo in a Text Editor")
    undo_stack = []
    redo_stack = []

    def do_action(action):
        undo_stack.append(action)
        redo_stack.clear()          # any new action erases the redo history
        print(f"  Did:  {action}")

    def undo():
        if not undo_stack:
            print("  Nothing to undo")
            return
        action = undo_stack.pop()
        redo_stack.append(action)
        print(f"  Undo: {action}")

    def redo():
        if not redo_stack:
            print("  Nothing to redo")
            return
        action = redo_stack.pop()
        undo_stack.append(action)
        print(f"  Redo: {action}")

    do_action("typed 'Hello'")
    do_action("typed ' World'")
    do_action("made text bold")
    undo()
    undo()
    redo()
    print()


# =======================================================================
# APPLICATION 2: Balanced Parentheses / Bracket Matching
# =======================================================================
def is_balanced(expression):
    """
    Time Complexity : O(n)
    Space Complexity: O(n) worst case (all opening brackets)
    """
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in expression:
        if ch in '([{':
            stack.append(ch)
        elif ch in ')]}':
            if not stack or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0


def demo_balanced_parentheses():
    print("APPLICATION 2: Balanced Parentheses Checking")
    tests = ["{[A+(B*C)]}", "([A+B)]", "(A+B", "func(x, [1,2,3], {a:1})"]
    for expr in tests:
        print(f"  is_balanced({expr!r}) -> {is_balanced(expr)}")
    print()


# =======================================================================
# APPLICATION 3: Browser Back Button (Stack of visited pages)
# =======================================================================
def demo_browser_back():
    print("APPLICATION 3: Browser Back Button")
    history = []
    for page in ["home.com", "news.com", "shop.com", "docs.com"]:
        history.append(page)
        print(f"  Visited: {page}")
    print("  Pressing Back twice:")
    for _ in range(2):
        current = history.pop()
        print(f"    Left {current}, now on {history[-1] if history else 'nothing'}")
    print()


# =======================================================================
# APPLICATION 4: Depth-First Search / Backtracking (maze exploration)
# =======================================================================
def demo_dfs_maze():
    """
    A tiny maze represented as a graph (dict of neighbours). DFS uses a
    stack to remember which paths still need exploring -- this is
    exactly how recursion works under the hood (Unit 1's call stack).
    """
    print("APPLICATION 4: Depth-First Search using an explicit Stack")
    maze = {
        "Start": ["A", "B"],
        "A": ["C"],
        "B": ["D"],
        "C": ["Exit"],
        "D": [],
        "Exit": [],
    }

    stack = ["Start"]
    visited = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.append(node)
        print(f"  Visiting: {node}")
        if node == "Exit":
            print("  Found the Exit!")
            break
        for neighbour in maze[node]:
            stack.append(neighbour)
    print("  Path explored:", visited)
    print()


if __name__ == "__main__":
    demo_undo_redo()
    demo_balanced_parentheses()
    demo_browser_back()
    demo_dfs_maze()

    print("""
ALGORITHM ANALYSIS -- Stack Operations
------------------------------------------
Operation      Array (fixed)   Dynamic Array (list)   Linked List
------------------------------------------------------------------
push             O(1)            O(1) amortized          O(1)
pop               O(1)            O(1)                     O(1)
peek                O(1)            O(1)                     O(1)
pop_value (search)   O(n)            O(n)                     O(n)
Space                  O(capacity)     O(n)                     O(n) + pointer
------------------------------------------------------------------

WHY push/pop ARE O(1): both only ever touch the TOP -- no shifting,
no traversal, regardless of how many elements are underneath.

WHY pop_value IS O(n): finding a value that ISN'T at the top requires
scanning past every element above it first.
""")
