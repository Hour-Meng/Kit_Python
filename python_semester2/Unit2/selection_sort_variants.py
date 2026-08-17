"""
UNIT 2 - Selection Sort: Ascending, Descending, and Implementation Styles
============================================================================
Builds on selection_original.py. That file's commented-out history
actually shows THREE different implementation styles you experimented
with in class -- this file cleans those up side by side, plus adds the
ASCENDING version (the final version in selection_original.py sorts
DESCENDING, using `if arr[j] > arr[min_index]`, which finds the MAXIMUM
each pass instead of the minimum).


FORMAL ALGORITHM (ascending order):
--------------------------------------
    SelectionSort(A, N)
    1. Start
    2. Set I = 0
    3. Repeat Steps 4 to 6 while I < N - 1
    4.     Set MIN_INDEX = I
    5.     Repeat Step 6 for J = I + 1 to N - 1
    6.         IF A[J] < A[MIN_INDEX] THEN Set MIN_INDEX = J
    7.     SWAP A[I] and A[MIN_INDEX]
    8.     Set I = I + 1
    9. Stop

IDEA: Find the SMALLEST remaining element and move it to the front,
one position at a time. (Your class version flips the comparison to
find the LARGEST instead, sorting descending -- both are valid, just
answer different questions.)
"""


# ---------------------------------------------------------------------
# METHOD 1: Selection Sort, ASCENDING order (the standard textbook version)
# ---------------------------------------------------------------------
def selection_sort_ascending(arr):
    """
    Time Complexity : O(n^2) in ALL cases (best, average, worst --
                       it always scans the remaining array to find
                       the minimum, even if already sorted)
    Space Complexity: O(1)
    Stable?         : No (can swap equal elements out of original order)
    """
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:      # looking for the SMALLEST
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


# ---------------------------------------------------------------------
# METHOD 2: Selection Sort, DESCENDING order (your class's final version)
# ---------------------------------------------------------------------
def selection_sort_descending(arr):
    """
    Exactly your selection_original.py final version -- flip '<' to '>'
    and you find the LARGEST remaining element each pass instead.
    """
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):
        max_index = i
        for j in range(i + 1, n):
            if arr[j] > arr[max_index]:      # looking for the LARGEST
                max_index = j
        arr[i], arr[max_index] = arr[max_index], arr[i]
    return arr


# ---------------------------------------------------------------------
# METHOD 3: The three implementation STYLES from your commented-out history
# ---------------------------------------------------------------------

# Style A: swap with tuple unpacking, RETURN the result (reusable)
def selection_sort_return_style(arr):
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]   # tuple swap
    return arr                                              # <- reusable elsewhere


# Style B: swap with a manual temp variable, PRINT the result (not reusable)
def selection_sort_print_style(nums):
    for i in range(len(nums)):
        min_index = i
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[min_index]:
                min_index = j
        temp = nums[i]                      # manual swap with a temp variable
        nums[i] = nums[min_index]
        nums[min_index] = temp
    print(nums)                              # <- printed inside the function only


if __name__ == "__main__":
    data = [5, 8, 7, 6, 5]
    print("Original array:", data, "\n")

    print("Method 1 (ascending)  ->", selection_sort_ascending(data))
    print("Method 2 (descending) ->", selection_sort_descending(data))

    print("\nStyle A (tuple swap, returns value):")
    result = selection_sort_return_style(data.copy())
    print("  result =", result, "  <- CAN be reused, e.g. result[0] =", result[0])

    print("\nStyle B (temp-variable swap, prints only):")
    selection_sort_print_style(data.copy())
    print("  (nothing returned -- calling code cannot reuse this value)")

    print("""
KEY LESSON -- return vs. print
---------------------------------
Style A (return the array) lets OTHER code use the sorted result:
    sorted_data = selection_sort_return_style(data)
    print(sorted_data[0])          # works fine

Style B (print inside the function) does NOT:
    x = selection_sort_print_style(data)
    print(x[0])                    # ERROR -- x is None, print() returns nothing!

RULE OF THUMB: functions that COMPUTE a result should RETURN it.
Only the outermost caller (like the code under `if __name__ == "__main__":`)
should decide whether to print it.

ALGORITHM ANALYSIS (Selection Sort)
--------------------------------------
Best / Average / Worst Case : O(n^2)  -- always, no early-exit possible
Space Complexity              : O(1)  -- in-place
Stable                          : No
Number of swaps                  : O(n)  -- at most 1 swap per outer pass,
                                             fewer than Bubble Sort's swaps
""")
