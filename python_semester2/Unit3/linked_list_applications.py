"""
UNIT 3 - Applications of Linked Lists
========================================
Covers the syllabus line "Applications of Linked list" with four real,
runnable examples -- not just a bullet-point list.
"""


# =======================================================================
# APPLICATION 1: Polynomial Representation and Addition
# =======================================================================
# A classic exam question. Each term of a polynomial (coefficient and
# exponent) becomes one node. Adding two polynomials means merging two
# linked lists, combining terms with matching exponents.

class TermNode:
    def __init__(self, coefficient, exponent):
        self.coefficient = coefficient
        self.exponent = exponent
        self.next = None


class Polynomial:
    def __init__(self):
        self.head = None

    def insert_term(self, coefficient, exponent):
        """Keeps terms sorted by exponent, descending (standard form)."""
        if coefficient == 0:
            return
        new_node = TermNode(coefficient, exponent)
        if self.head is None or self.head.exponent < exponent:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        while current.next is not None and current.next.exponent >= exponent:
            current = current.next
        new_node.next = current.next
        current.next = new_node

    def display(self):
        current = self.head
        terms = []
        while current is not None:
            terms.append(f"{current.coefficient}x^{current.exponent}")
            current = current.next
        print(" + ".join(terms) if terms else "0")

    def add(self, other):
        """Time Complexity: O(n + m) -- one pass through both polynomials."""
        result = Polynomial()
        p1, p2 = self.head, other.head
        while p1 is not None and p2 is not None:
            if p1.exponent == p2.exponent:
                result.insert_term(p1.coefficient + p2.coefficient, p1.exponent)
                p1 = p1.next
                p2 = p2.next
            elif p1.exponent > p2.exponent:
                result.insert_term(p1.coefficient, p1.exponent)
                p1 = p1.next
            else:
                result.insert_term(p2.coefficient, p2.exponent)
                p2 = p2.next
        while p1 is not None:
            result.insert_term(p1.coefficient, p1.exponent)
            p1 = p1.next
        while p2 is not None:
            result.insert_term(p2.coefficient, p2.exponent)
            p2 = p2.next
        return result


def demo_polynomial():
    print("APPLICATION 1: Polynomial Addition")
    p1 = Polynomial()
    for coeff, exp in [(5, 2), (3, 1), (2, 0)]:      # 5x^2 + 3x + 2
        p1.insert_term(coeff, exp)

    p2 = Polynomial()
    for coeff, exp in [(4, 2), (7, 0)]:              # 4x^2 + 7
        p2.insert_term(coeff, exp)

    print("  Polynomial 1: ", end=""); p1.display()
    print("  Polynomial 2: ", end=""); p2.display()
    result = p1.add(p2)
    print("  Sum:          ", end=""); result.display()
    print()


# =======================================================================
# APPLICATION 2: Undo Functionality (using a Stack built from a Linked List)
# =======================================================================
class UndoStack:
    """
    A stack is really just a singly linked list where every operation
    happens at the head -- this is the SAME idea as Unit 4's stack, but
    seeing it as a direct linked-list application here.
    """
    def __init__(self):
        self.head = None

    def push_action(self, action):
        node = SNode(action)
        node.next = self.head
        self.head = node

    def undo(self):
        if self.head is None:
            return None
        action = self.head.data
        self.head = self.head.next
        return action


class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None


def demo_undo():
    print("APPLICATION 2: Undo Functionality (Text Editor)")
    history = UndoStack()
    for action in ["Type 'Hello'", "Type ' World'", "Bold text", "Change color"]:
        history.push_action(action)
        print(f"  Did: {action}")

    print("  --- pressing Ctrl+Z three times ---")
    for _ in range(3):
        print("  Undo ->", history.undo())
    print()


# =======================================================================
# APPLICATION 3: Browser History (Back / Forward, using a Doubly Linked List)
# =======================================================================
class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class BrowserHistory:
    """
    Needs BOTH directions -- Back AND Forward -- so a doubly linked
    list is the natural fit (a plain stack can only go one way).
    """
    def __init__(self, homepage):
        self.current = DNode(homepage)

    def visit(self, url):
        new_node = DNode(url)
        new_node.prev = self.current
        self.current.next = new_node          # visiting a new page erases "forward" history
        self.current = new_node

    def back(self):
        if self.current.prev is not None:
            self.current = self.current.prev
        return self.current.data

    def forward(self):
        if self.current.next is not None:
            self.current = self.current.next
        return self.current.data


def demo_browser_history():
    print("APPLICATION 3: Browser History (Back / Forward)")
    browser = BrowserHistory("home.com")
    for site in ["news.com", "shop.com", "docs.com"]:
        browser.visit(site)
        print(f"  Visited: {site}")

    print("  Back    ->", browser.back())     # shop.com
    print("  Back    ->", browser.back())     # news.com
    print("  Forward ->", browser.forward())  # shop.com
    print()


# =======================================================================
# APPLICATION 4: Round-Robin Turn Order (using a Circular Linked List)
# =======================================================================
class PlayerNode:
    def __init__(self, name):
        self.name = name
        self.next = None


class TurnOrder:
    """
    A multiplayer game (or a music playlist on repeat, or round-robin
    CPU scheduling) needs to cycle through participants FOREVER, with
    no "last" player -- a perfect fit for a circular linked list.
    """
    def __init__(self, players):
        self.current = None
        tail = None
        for name in players:
            node = PlayerNode(name)
            if self.current is None:
                self.current = tail = node
                node.next = node
            else:
                tail.next = node
                node.next = self.current
                tail = node

    def next_turn(self):
        player = self.current.data if hasattr(self.current, "data") else self.current.name
        self.current = self.current.next
        return player


def demo_turn_order():
    print("APPLICATION 4: Round-Robin Turn Order (Circular Linked List)")
    game = TurnOrder(["Alice", "Bob", "Chandra"])
    print("  Playing 7 turns (more than 3 players -> proves it wraps around):")
    for turn in range(7):
        print(f"    Turn {turn + 1}: {game.next_turn()}'s move")
    print()


if __name__ == "__main__":
    demo_polynomial()
    demo_undo()
    demo_browser_history()
    demo_turn_order()

    print("""
SUMMARY -- Which Linked List Type Powers Each Application
--------------------------------------------------------------
Polynomial addition   -> Singly Linked List (sorted by exponent)
Undo functionality     -> Singly Linked List (used as a stack)
Browser history          -> Doubly Linked List (needs Back AND Forward)
Round-robin turn order     -> Circular Linked List (never "ends")
""")
