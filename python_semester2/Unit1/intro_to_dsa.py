"""
UNIT 1 - Introduction to Data Structures and Algorithms
=========================================================

WHAT IS A DATA STRUCTURE?
    A specific way of organizing and storing data in memory so it can be
    used efficiently. Examples: list, tuple, dict, set, linked list,
    stack, queue, tree, graph, hash table.

WHAT IS AN ALGORITHM?
    A finite, well-defined sequence of steps that solves a problem or
    performs a computation. A recipe for the computer.

WHY BOTH MATTER TOGETHER:
    The SAME problem can be solved with different data structures, and
    the choice of data structure massively changes the algorithm's
    speed. This file demonstrates that with one concrete example:
    "does this collection contain value X?"
"""

import time
import random


# ---------------------------------------------------------------------
# METHOD 1: Membership check using a LIST  ->  O(n)
# ---------------------------------------------------------------------
def contains_using_list(data_list, target):
    """
    Scans every element one by one until it finds the target
    (or reaches the end). This is a LINEAR SEARCH.

    Time Complexity : O(n)  -> worst case checks every element
    Space Complexity: O(1)  -> no extra memory used
    """
    for item in data_list:            # runs up to n times
        if item == target:
            return True
    return False


# ---------------------------------------------------------------------
# METHOD 2: Membership check using a SET (hash table)  ->  O(1) average
# ---------------------------------------------------------------------
def contains_using_set(data_set, target):
    """
    A set is built on a HASH TABLE (covered fully in Unit 5). Instead of
    scanning, it jumps directly to where the value SHOULD be.

    Time Complexity : O(1) average  -> direct hash lookup
    Space Complexity: O(1)          -> no extra memory used per call
                                        (the set itself costs O(n) to build)
    """
    return target in data_set


# ---------------------------------------------------------------------
# METHOD 3: Membership check using a SORTED LIST + Binary Search -> O(log n)
# ---------------------------------------------------------------------
def contains_using_binary_search(sorted_list, target):
    """
    If the data structure is already SORTED, we don't need a hash table
    to beat O(n) -- we can repeatedly cut the search space in half.
    (Binary Search is covered in full detail in Unit 2.)

    Time Complexity : O(log n)
    Space Complexity: O(1)
    """
    low, high = 0, len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == target:
            return True
        elif sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return False


# ---------------------------------------------------------------------
# DEMO: same question, three data structures, very different speed
# ---------------------------------------------------------------------
if __name__ == "__main__":
    n = 200_000
    numbers = list(range(n))          # already sorted 0 .. n-1
    random.shuffle(numbers)           # shuffle for the list/set versions

    number_set = set(numbers)
    sorted_numbers = sorted(numbers)

    target = n - 1                    # a worst-case target (near/at the end)

    print(f"Searching for {target} among {n:,} numbers\n")

    start = time.perf_counter()
    contains_using_list(numbers, target)
    print(f"List scan        (O(n))      : {time.perf_counter() - start:.6f} sec")

    start = time.perf_counter()
    contains_using_set(number_set, target)
    print(f"Set lookup       (O(1) avg)  : {time.perf_counter() - start:.6f} sec")

    start = time.perf_counter()
    contains_using_binary_search(sorted_numbers, target)
    print(f"Binary search    (O(log n))  : {time.perf_counter() - start:.6f} sec")

    print("""
TAKEAWAY:
    All three answer the exact same question ("is X in here?") correctly.
    Choosing the right DATA STRUCTURE for the job is often more important
    than micro-optimizing the algorithm's code -- this is the central
    theme of the entire DSA course.
""")
