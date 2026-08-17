"""
UNIT 2 - Quick Sort
=====================
NOT covered in the files you uploaded -- added here to complete the
syllabus (Unit II lists Quick Sort explicitly).

IDEA: Pick a PIVOT element. Partition the array so everything smaller
than the pivot ends up on its left, and everything bigger ends up on
its right. The pivot is now in its FINAL sorted position. Recursively
repeat on the left and right partitions.


FORMAL ALGORITHM:
---------------------
    QuickSort(A, LOW, HIGH)
    1. Start
    2. IF LOW < HIGH THEN
    3.     Set PIVOT_INDEX = Partition(A, LOW, HIGH)
    4.     QuickSort(A, LOW, PIVOT_INDEX - 1)
    5.     QuickSort(A, PIVOT_INDEX + 1, HIGH)
    6. Stop

    Partition(A, LOW, HIGH)
    1. Set PIVOT = A[HIGH]           # choose the last element as pivot
    2. Set I = LOW - 1
    3. Repeat Step 4 for J = LOW to HIGH - 1
    4.     IF A[J] <= PIVOT THEN
                Set I = I + 1
                SWAP A[I] and A[J]
    5. SWAP A[I+1] and A[HIGH]
    6. Return I + 1                  # final index of the pivot
"""


# ---------------------------------------------------------------------
# METHOD 1: Standard Quick Sort (Lomuto partition scheme, last element as pivot)
# ---------------------------------------------------------------------
def quick_sort(arr):
    """
    Time Complexity : O(n log n) average case, O(n^2) worst case
    Space Complexity: O(log n) average (recursion stack), O(n) worst case
    Stable?         : No
    """
    arr = arr.copy()
    _quick_sort_helper(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_helper(arr, low, high):
    if low < high:
        pivot_index = _partition(arr, low, high)
        _quick_sort_helper(arr, low, pivot_index - 1)   # left of pivot
        _quick_sort_helper(arr, pivot_index + 1, high)  # right of pivot


def _partition(arr, low, high):
    pivot = arr[high]           # choose last element as pivot
    i = low - 1                 # boundary of "smaller than pivot" region
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]   # place pivot in final spot
    return i + 1


# ---------------------------------------------------------------------
# METHOD 2: Quick Sort using list comprehensions (short, but O(n) extra space)
# ---------------------------------------------------------------------
def quick_sort_functional(arr):
    """
    A compact, easy-to-read version that builds brand new lists instead
    of partitioning in place. Great for understanding the CONCEPT,
    less efficient in practice than Method 1.

    Time Complexity : O(n log n) average, O(n^2) worst case
    Space Complexity: O(n) at every level  -> more memory than Method 1
    """
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]                      # middle element as pivot
    smaller = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    larger = [x for x in arr if x > pivot]
    return quick_sort_functional(smaller) + equal + quick_sort_functional(larger)


# ---------------------------------------------------------------------
# METHOD 3: Quick Sort with a printed trace of each partition step
# ---------------------------------------------------------------------
def quick_sort_with_trace(arr):
    arr = arr.copy()
    _quick_sort_trace_helper(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_trace_helper(arr, low, high):
    if low < high:
        pivot_index = _partition(arr, low, high)
        print(f"  Partitioned around pivot {arr[pivot_index]} -> {arr}  (pivot now at index {pivot_index})")
        _quick_sort_trace_helper(arr, low, pivot_index - 1)
        _quick_sort_trace_helper(arr, pivot_index + 1, high)


if __name__ == "__main__":
    data = [10, 7, 8, 9, 1, 5]
    print("Original array:", data, "\n")

    print("Method 1 (Lomuto partition, in-place) quick_sort()            ->", quick_sort(data))
    print("Method 2 (functional, new lists)      quick_sort_functional() ->", quick_sort_functional(data))

    print("\nMethod 3 (traced) quick_sort_with_trace():")
    quick_sort_with_trace(data)

    print("""
ALGORITHM ANALYSIS
---------------------
Best / Average Case : O(n log n)  -- pivot roughly splits the array in half
Worst Case            : O(n^2)     -- happens when the pivot is ALWAYS the
                                       smallest or largest element (e.g. an
                                       already-sorted array with last-element
                                       pivot selection)
Space Complexity        : O(log n) average (just the recursion stack)
Stable                    : No -- equal elements CAN change relative order

WHY WORST CASE HAPPENS: if the input is already sorted and we always
pick the LAST element as pivot, every partition only removes ONE
element from consideration (n-1, n-2, n-3, ...), degrading to O(n^2) --
exactly like the triangular loop pattern from Unit 1.

FIX: pick a RANDOM pivot (or the median of three) to make worst-case
behavior extremely unlikely in practice.
""")
