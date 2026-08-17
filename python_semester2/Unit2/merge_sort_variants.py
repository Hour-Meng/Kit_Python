"""
UNIT 2 - Merge Sort: Alternate Implementation + Full Analysis
==================================================================
Builds on MergeSort_original.py (the in-place-parameter version we
wrote in class, which passes sub-lists and writes results back into
the SAME list objects via `a[k] = ...`). This file adds the more
common "return a new list" style, plus the full algorithm analysis.

Ties back to Unit 1: this is exactly the T(n) = 2T(n/2) + n recurrence
covered in master_theorem_examples.py -- CASE 2 of the Master Theorem,
giving O(n log n).


FORMAL ALGORITHM (divide and conquer):
------------------------------------------
    MergeSort(A, LOW, HIGH)
    1. Start
    2. IF LOW < HIGH THEN
    3.     Set MID = (LOW + HIGH) / 2
    4.     MergeSort(A, LOW, MID)         # sort left half
    5.     MergeSort(A, MID + 1, HIGH)    # sort right half
    6.     Merge(A, LOW, MID, HIGH)       # combine both sorted halves
    7. Stop
"""


# ---------------------------------------------------------------------
# METHOD 1: "Return a new list" style (most common in interviews/exams)
# ---------------------------------------------------------------------
def merge_sort_return(arr):
    """
    Time Complexity : O(n log n) in ALL cases (best, average, worst)
    Space Complexity: O(n)  -> new lists are created at every merge step
    Stable?         : Yes
    """
    if len(arr) <= 1:
        return arr                          # base case: already "sorted"

    mid = len(arr) // 2
    left = merge_sort_return(arr[:mid])     # T(n/2)
    right = merge_sort_return(arr[mid:])    # T(n/2)
    return _merge(left, right)              # O(n) combine step


def _merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])     # leftover elements (already sorted)
    result.extend(right[j:])
    return result


# ---------------------------------------------------------------------
# METHOD 2: In-place-index style (sorts within ONE array, low memory)
# ---------------------------------------------------------------------
def merge_sort_inplace(arr, low=0, high=None):
    """
    Sorts using LOW/HIGH indices into the SAME array, avoiding the
    extra list-slicing of Method 1. This matches the formal algorithm
    pseudocode above most closely.

    Time Complexity : O(n log n)
    Space Complexity: O(n)  -> still needs a temporary array during merge
                               (true O(1)-extra in-place merge sort exists
                                but is significantly more complex)
    """
    if high is None:
        high = len(arr) - 1
    if low < high:
        mid = (low + high) // 2
        merge_sort_inplace(arr, low, mid)
        merge_sort_inplace(arr, mid + 1, high)
        _merge_inplace(arr, low, mid, high)


def _merge_inplace(arr, low, mid, high):
    left_part = arr[low:mid + 1]
    right_part = arr[mid + 1:high + 1]
    i = j = 0
    k = low
    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            arr[k] = left_part[i]; i += 1
        else:
            arr[k] = right_part[j]; j += 1
        k += 1
    while i < len(left_part):
        arr[k] = left_part[i]; i += 1; k += 1
    while j < len(right_part):
        arr[k] = right_part[j]; j += 1; k += 1


if __name__ == "__main__":
    data = [9, 3, 7, 5, 6, 4, 8, 2]
    print("Original array:", data, "\n")

    print("Method 1 (return new list) merge_sort_return() ->", merge_sort_return(data))

    data2 = data.copy()
    merge_sort_inplace(data2)
    print("Method 2 (in-place indices) merge_sort_inplace() ->", data2)

    print("""
ALGORITHM ANALYSIS
---------------------
Best / Average / Worst Case : O(n log n)  -- ALWAYS, regardless of input order
                               (unlike Bubble/Insertion Sort, there's no
                                "lucky" already-sorted shortcut)
Space Complexity              : O(n)      -- needs extra arrays to merge into
Stable                          : Yes     -- equal elements keep their order
                                             ('<=' in the merge step, not '<')

WHY O(n log n): the array is split in half log(n) times (until pieces
of size 1 remain), and merging all pieces back together at EACH of
those log(n) levels costs O(n) total -- giving n * log(n) overall.
This matches T(n) = 2T(n/2) + n from Unit 1's Master Theorem file.
""")
