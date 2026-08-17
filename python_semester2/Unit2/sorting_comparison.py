"""
UNIT 2 - BONUS: All Sorting Algorithms Compared
===================================================
Ties together every sort covered in this unit: Bubble, Selection,
Insertion, Merge, Quick, and Bucket Sort. Runs them all on the SAME
data and TIMES them, so you can see the Big-O differences from Unit 1
show up as real, measurable differences in speed.
"""

import time
import random
import sys

sys.path.append("../04_BubbleSort")
sys.path.append("../05_SelectionSort")
sys.path.append("../06_InsertionSort")
sys.path.append("../07_MergeSort")
sys.path.append("../08_QuickSort")
sys.path.append("../09_BucketSort")


# ---------------------------------------------------------------------
# Self-contained copies of each sort (so this file runs standalone)
# ---------------------------------------------------------------------
def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    smaller = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    larger = [x for x in arr if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


def bucket_sort(arr, bucket_count=10):
    if not arr:
        return []
    minimum, maximum = min(arr), max(arr)
    value_range = (maximum - minimum) or 1
    buckets = [[] for _ in range(bucket_count)]
    for value in arr:
        index = int((value - minimum) * (bucket_count - 1) / value_range)
        buckets[index].append(value)
    result = []
    for bucket in buckets:
        result.extend(insertion_sort(bucket))
    return result


def python_builtin_sort(arr):
    return sorted(arr)     # Python's Timsort, O(n log n) -- for reference


# ---------------------------------------------------------------------
# Benchmark: run every algorithm on the SAME random data, time each one
# ---------------------------------------------------------------------
def benchmark(size):
    data = [random.randint(0, 10_000) for _ in range(size)]

    algorithms = [
        ("Bubble Sort    O(n^2)", bubble_sort),
        ("Selection Sort O(n^2)", selection_sort),
        ("Insertion Sort O(n^2)", insertion_sort),
        ("Merge Sort     O(n log n)", merge_sort),
        ("Quick Sort     O(n log n) avg", quick_sort),
        ("Bucket Sort    O(n + k)", bucket_sort),
        ("Python sorted()  O(n log n)", python_builtin_sort),
    ]

    print(f"\nSorting {size:,} random elements:")
    results = []
    for name, func in algorithms:
        start = time.perf_counter()
        sorted_result = func(data)
        elapsed = time.perf_counter() - start
        results.append((name, elapsed))
        assert sorted_result == sorted(data), f"{name} produced an incorrect result!"

    results.sort(key=lambda x: x[1])
    for name, elapsed in results:
        print(f"  {name:<32} {elapsed:.5f} sec")


if __name__ == "__main__":
    print("Verifying every algorithm sorts correctly on a small test array...")
    test_data = [5, 2, 9, 1, 5, 6, 3, 8, 7, 4]
    for name, func in [
        ("Bubble", bubble_sort), ("Selection", selection_sort),
        ("Insertion", insertion_sort), ("Merge", merge_sort),
        ("Quick", quick_sort), ("Bucket", bucket_sort),
    ]:
        result = func(test_data)
        status = "OK" if result == sorted(test_data) else "WRONG"
        print(f"  {name:<10} -> {result}   [{status}]")

    benchmark(200)
    benchmark(2_000)

    print("""
COMPARISON TABLE
-----------------------------------------------------------------------
Algorithm        Best        Average     Worst       Space     Stable
-----------------------------------------------------------------------
Bubble Sort       O(n)        O(n^2)      O(n^2)      O(1)      Yes
Selection Sort    O(n^2)      O(n^2)      O(n^2)      O(1)      No
Insertion Sort    O(n)        O(n^2)      O(n^2)      O(1)      Yes
Merge Sort        O(n log n)  O(n log n)  O(n log n)  O(n)      Yes
Quick Sort        O(n log n)  O(n log n)  O(n^2)      O(log n)  No
Bucket Sort       O(n+k)      O(n+k)      O(n^2)      O(n+k)    Yes
-----------------------------------------------------------------------

RULE OF THUMB FOR EXAMS:
  - Small or nearly-sorted array         -> Insertion Sort
  - Guaranteed O(n log n), stability matters -> Merge Sort
  - Fastest in practice, average case matters -> Quick Sort
  - Known, evenly-spread numeric range    -> Bucket Sort
  - Teaching / simplicity only             -> Bubble or Selection Sort
""")
