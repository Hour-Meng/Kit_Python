"""
UNIT 2 - Insertion Sort
=========================
NOT covered in the files you uploaded -- added here to complete the
syllabus (Unit II lists Insertion Sort explicitly).

IDEA: Build the sorted portion of the array ONE element at a time,
like sorting playing cards in your hand -- pick up the next card and
slide it into its correct position among the cards you're already
holding.


FORMAL ALGORITHM (same numbered style used in class):
--------------------------------------------------------
    InsertionSort(A, N)
    1. Start
    2. Set I = 1
    3. Repeat Steps 4 to 8 while I < N
    4.     Set KEY = A[I]
    5.     Set J = I - 1
    6.     Repeat Step 7 while J >= 0 AND A[J] > KEY
    7.         Set A[J+1] = A[J]
               Set J = J - 1
    8.     Set A[J+1] = KEY
    9.     Set I = I + 1
    10. Stop
"""


# ---------------------------------------------------------------------
# METHOD 1: Standard Insertion Sort
# ---------------------------------------------------------------------
def insertion_sort(arr):
    """
    Time Complexity : O(n^2) worst & average case, O(n) BEST case
                       (already-sorted input -- the inner while never runs)
    Space Complexity: O(1)  -> sorts in place
    Stable?         : Yes
    """
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]     # shift the bigger element right
            j -= 1
        arr[j + 1] = key            # drop KEY into its correct slot
    return arr


# ---------------------------------------------------------------------
# METHOD 2: Insertion Sort using swaps instead of shifting (simpler, slower)
# ---------------------------------------------------------------------
def insertion_sort_with_swaps(arr):
    """
    A more beginner-friendly version: instead of shifting elements and
    placing KEY once, it repeatedly SWAPS the new element backward one
    step at a time. Does more work than Method 1 but is easier to trace.

    Time Complexity : O(n^2)
    Space Complexity: O(1)
    """
    arr = arr.copy()
    for i in range(1, len(arr)):
        j = i
        while j > 0 and arr[j - 1] > arr[j]:
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            j -= 1
    return arr


# ---------------------------------------------------------------------
# METHOD 3: Insertion Sort with a printed trace, pass by pass
# ---------------------------------------------------------------------
def insertion_sort_with_trace(arr):
    arr = arr.copy()
    print(f"  Start: {arr}")
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        print(f"  After inserting arr[{i}]={key}: {arr}")
    return arr


if __name__ == "__main__":
    data = [9, 5, 1, 4, 3]
    print("Original array:", data, "\n")

    print("Method 1 (standard, shifting)  insertion_sort()            ->", insertion_sort(data))
    print("Method 2 (swap-based)          insertion_sort_with_swaps() ->", insertion_sort_with_swaps(data))

    print("\nMethod 3 (traced) insertion_sort_with_trace():")
    insertion_sort_with_trace(data)

    print("""
ALGORITHM ANALYSIS
---------------------
Best Case  (already sorted)    : O(n)     -- inner while loop never runs
Average Case                    : O(n^2)
Worst Case (reverse sorted)     : O(n^2)  -- every new element shifts to the very front
Space Complexity                 : O(1)   -- in-place
Stable                            : Yes

WHY IT MATTERS: Insertion Sort is FAST on small or nearly-sorted
arrays (its O(n) best case), which is why many real sorting libraries
(like Python's Timsort) switch to Insertion Sort for small sub-arrays
inside a larger Merge Sort / Quick Sort.
""")
