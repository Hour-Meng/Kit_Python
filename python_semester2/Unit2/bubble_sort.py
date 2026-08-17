"""
UNIT 2 - Bubble Sort
======================
NOT covered in the files you uploaded -- added here to complete the
syllabus (Unit II lists Bubble Sort explicitly).

IDEA: Repeatedly compare ADJACENT pairs and swap them if they're in
the wrong order. The largest unsorted value "bubbles up" to its
correct position at the end, one full pass at a time.


FORMAL ALGORITHM (same numbered style used in class):
--------------------------------------------------------
    BubbleSort(A, N)
    1. Start
    2. Set I = 0
    3. Repeat Steps 4 to 7 while I < N - 1
    4.     Set J = 0
    5.     Repeat Step 6 while J < N - I - 1
    6.         IF A[J] > A[J+1] THEN SWAP A[J] and A[J+1]
               Set J = J + 1
    7.     Set I = I + 1
    8. Stop
"""


# ---------------------------------------------------------------------
# METHOD 1: Standard Bubble Sort
# ---------------------------------------------------------------------
def bubble_sort(arr):
    """
    Time Complexity : O(n^2) worst & average case, O(n) best case (optimized version)
    Space Complexity: O(1)  -> sorts in place
    Stable?         : Yes   -> equal elements keep their relative order
    """
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):                 # I loop
        for j in range(n - i - 1):         # J loop -- shrinks each pass
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# ---------------------------------------------------------------------
# METHOD 2: Optimized Bubble Sort -- stop early if already sorted
# ---------------------------------------------------------------------
def bubble_sort_optimized(arr):
    """
    Adds a 'swapped' flag: if a full pass makes ZERO swaps, the array
    is already sorted and we can stop immediately.

    Time Complexity : O(n^2) worst case, but O(n) BEST case
                       (a single pass over an already-sorted array)
    Space Complexity: O(1)
    """
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:                    # nothing moved this pass
            break                            # -> already sorted, stop early
    return arr


# ---------------------------------------------------------------------
# METHOD 3: Bubble Sort with a printed trace, pass by pass
# ---------------------------------------------------------------------
def bubble_sort_with_trace(arr):
    arr = arr.copy()
    n = len(arr)
    print(f"  Start: {arr}")
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        print(f"  After pass {i + 1}: {arr}")
        if not swapped:
            print("  No swaps made -- array is sorted, stopping early")
            break
    return arr


if __name__ == "__main__":
    data = [5, 1, 4, 2, 8]
    print("Original array:", data, "\n")

    print("Method 1 (standard)  bubble_sort()           ->", bubble_sort(data))
    print("Method 2 (optimized) bubble_sort_optimized()  ->", bubble_sort_optimized(data))

    print("\nMethod 3 (traced) bubble_sort_with_trace():")
    bubble_sort_with_trace(data)

    print("""
ALGORITHM ANALYSIS
---------------------
Best Case    (already sorted)     : O(n)     -- only with the optimized version
Average Case                       : O(n^2)
Worst Case   (reverse sorted)      : O(n^2)
Space Complexity                    : O(1)   -- in-place, no extra array needed
Stable                               : Yes
Comparisons (unoptimized, always)     : n(n-1)/2
""")
