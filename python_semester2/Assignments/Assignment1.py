students = [
    (105, 67), (102, 89), (110, 45), (101, 78), (108, 92),
    (103, 55), (107, 71), (104, 88), (109, 60), (106, 95)
]


def bubble_sort(arr):
    """Sort by marks in ascending order."""
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j][1] > arr[j + 1][1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def merge(left, right):
    """Merge two lists sorted by marks in descending order."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    """Sort by marks in descending order."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def linear_search(arr, roll_number):
    """Find a student by roll number; return marks or -1."""
    for roll, marks in arr:
        if roll == roll_number:
            return marks
    return -1


def binary_search(sorted_by_marks, target_marks):
    """
    Find a student with the given mark value in a list sorted by marks
    in ascending order. Returns the matching (roll_number, marks) tuple or -1.

    Binary search works correctly here ONLY because the list is sorted by marks.
    Each step compares the target with the middle element and discards half of
    the remaining list based on ordering. If the list were unsorted, we could
    not know which half might contain the target, so the algorithm would fail.
    """
    low = 0
    high = len(sorted_by_marks) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_by_marks[mid][1] == target_marks:
            return sorted_by_marks[mid]
        elif sorted_by_marks[mid][1] < target_marks:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# --- Part (a): sorting ---
sorted_asc = bubble_sort(students.copy())
print("After bubble_sort (ascending by marks):")
print(sorted_asc)

sorted_desc = merge_sort(students.copy())
print("\nAfter merge_sort (descending by marks):")
print(sorted_desc)

# --- Part (c): searching ---
print("\nlinear_search(students, 104):", linear_search(students, 104))
print("linear_search(students, 999):", linear_search(students, 999))
print("binary_search(sorted_asc, 78):", binary_search(sorted_asc, 78))
print("binary_search(sorted_asc, 100):", binary_search(sorted_asc, 100))


# ---------------------------------------------------------------------------
# Complexity analysis (written answers)
# ---------------------------------------------------------------------------
#
# bubble_sort (as implemented above):
#   Time  — Best:    O(n^2) (still scans all pairs; no early-exit flag)
#           Average: O(n^2)
#           Worst:   O(n^2)
#   Space — O(1)     (in-place; only a few variables)
#
# merge_sort (as implemented above):
#   Time  — Best:    O(n log n)
#           Average: O(n log n)
#           Worst:   O(n log n)
#   Space — O(n)     (new lists created during merge at each level)
#
# 10,000 records — worst-case comparisons:
#   linear_search:  n = 10,000  →  up to 10,000 comparisons
#   binary_search:  log2(10,000) ≈ 13.29  →  about 14 comparisons
#
# Recommendation for frequent additions to a nearly sorted list:
#   Insertion sort (or bubble sort with an early-exit "no swap" flag) is best.
#   When data are nearly sorted, insertion sort runs in O(n) time because each
#   new record moves only a few positions. Merge sort always costs O(n log n),
#   so it does extra work when the list is already almost in order.
#
# Stability:
#   bubble_sort is STABLE — we swap only when marks are strictly greater (>),
#   so equal marks keep their original relative order.
#   merge_sort is STABLE — when two marks are equal, we take from the left half
#   first (>= on the left side), preserving earlier records.
#   Stability matters for student records because two students with the same
#   marks should keep a consistent order (e.g. by roll number or entry order)
#   when reports are printed or exported.
