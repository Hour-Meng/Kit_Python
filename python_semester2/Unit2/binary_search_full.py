"""
UNIT 2 - Binary Search: Formal Algorithm + Multiple Implementations
========================================================================
This combines the class algorithm (written by hand, 1-indexed style)
with the two Python versions from BSA_original.py and
BinarySearch_original.py, plus a correction and a recursive version.

REQUIREMENT: Binary Search only works on a SORTED array.


FORMAL ALGORITHM (as written in class notes, 1-indexed):
----------------------------------------------------------
    BinarySearch(ARR, N, KEY)
    1. Start
    2. Set LOW = 1, HIGH = N
    3. Repeat Steps 4 to 7 while LOW <= HIGH
    4.     Set MID = (LOW + HIGH) / 2
    5.     IF KEY == ARR[MID] THEN GOTO Step 8
    6.     ELSE IF KEY > ARR[MID] THEN Set LOW = MID + 1
    7.     ELSE Set HIGH = MID - 1
    8. IF LOW <= HIGH THEN PRINT MID, "Found"
       ELSE PRINT "Key not found!"
    9. Stop

NOTE ON INDEXING: the handwritten algorithm is 1-INDEXED (LOW starts at
1, matching pen-and-paper array positions 1..N -- common in textbook
pseudocode). Python lists are 0-INDEXED, so every implementation below
starts LOW at 0 instead. This 1-indexed -> 0-indexed translation is a
classic source of off-by-one bugs -- watch for it in exams.
"""


# ---------------------------------------------------------------------
# METHOD 1: Iterative Binary Search (0-indexed, matches BSA_original.py)
# ---------------------------------------------------------------------
def binary_search(arr, key):
    """
    Time Complexity : O(log n)
    Space Complexity: O(1)
    """
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if key == arr[mid]:
            return mid
        elif key > arr[mid]:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# ---------------------------------------------------------------------
# METHOD 2: Recursive Binary Search
# ---------------------------------------------------------------------
def binary_search_recursive(arr, key, low=0, high=None):
    """
    Same algorithm, expressed recursively -- ties directly into the
    Master Theorem example from Unit 1 (master_theorem_examples.py):
    T(n) = T(n/2) + O(1)  ->  O(log n)

    Time Complexity : O(log n)
    Space Complexity: O(log n)  -> the recursion stack is log n deep
                                    (worse than the iterative O(1)!)
    """
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if key == arr[mid]:
        return mid
    elif key > arr[mid]:
        return binary_search_recursive(arr, key, mid + 1, high)
    else:
        return binary_search_recursive(arr, key, low, mid - 1)


# ---------------------------------------------------------------------
# METHOD 3: Binary Search with a printed TRACE (great for exam answers)
# ---------------------------------------------------------------------
def binary_search_with_trace(arr, key):
    """
    Prints every step, exactly the kind of trace table expected when
    you're asked to "show your work" on an exam.
    """
    low, high = 0, len(arr) - 1
    step = 1
    while low <= high:
        mid = (low + high) // 2
        print(f"  Step {step}: low={low}, high={high}, mid={mid}, arr[mid]={arr[mid]}")
        if key == arr[mid]:
            print(f"  -> MATCH! '{key}' found at index {mid}")
            return mid
        elif key > arr[mid]:
            print(f"  -> {key} > {arr[mid]}, discard left half, low = {mid + 1}")
            low = mid + 1
        else:
            print(f"  -> {key} < {arr[mid]}, discard right half, high = {mid - 1}")
            high = mid - 1
        step += 1
    print(f"  -> low ({low}) > high ({high}): search space empty, key not found")
    return -1


if __name__ == "__main__":
    # NOTE: the array MUST be sorted for binary search to work correctly
    sorted_numbers = [1, 2, 3, 4, 7, 12, 55, 78, 100, 200]

    print("Array:", sorted_numbers, "\n")

    print("Method 1 (iterative)  binary_search(78)           ->", binary_search(sorted_numbers, 78))
    print("Method 2 (recursive)  binary_search_recursive(78)  ->", binary_search_recursive(sorted_numbers, 78))

    print("\nMethod 3 (traced) binary_search_with_trace(42):")
    binary_search_with_trace(sorted_numbers, 42)   # 42 is NOT in the array -> demonstrates "not found"

    print("""
CORRECTION -- BSA_original.py
--------------------------------
The original file has this line:

    index = binarySearch(arrs, 4, key=6)
    print(index)  # Output: 2

But arrs = [1, 2, 3, 4] does NOT contain 6, so the ACTUAL output is
-1, not 2. This is a good reminder to always double check comments
against what the code really does -- try running BSA_original.py
yourself and compare!

CORRECTION -- BinarySearch_original.py
------------------------------------------
This version returns 404 as a "not found" flag instead of -1. That
works, but -1 is the CONVENTIONAL sentinel value in Python/DSA (it can
never be a valid index), so prefer -1 in your own exam answers unless
told otherwise.
""")
