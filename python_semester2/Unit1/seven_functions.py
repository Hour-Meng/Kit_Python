"""
UNIT 1 - The Seven Functions Used in Algorithm Analysis
==========================================================

These seven growth-rate functions cover almost every algorithm you will
meet in this course, ranked from FASTEST to SLOWEST as n grows:

    1. Constant       O(1)
    2. Logarithmic    O(log n)
    3. Linear         O(n)
    4. Linearithmic   O(n log n)
    5. Quadratic      O(n^2)
    6. Cubic          O(n^3)
    7. Exponential    O(2^n)

Each function below is a REAL code example of that exact complexity
class, so you can see -- not just memorize -- what each one looks like.
"""

import time


# 1. CONSTANT -- O(1)
def constant_time(arr):
    """Accessing one element by index never depends on the array size."""
    return arr[0] if arr else None


# 2. LOGARITHMIC -- O(log n)
def logarithmic_time(arr, target):
    """Binary Search -- halves the search space every step."""
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# 3. LINEAR -- O(n)
def linear_time(arr):
    """Touch every element exactly once."""
    total = 0
    for value in arr:
        total += value
    return total


# 4. LINEARITHMIC -- O(n log n)
def linearithmic_time(arr):
    """Merge Sort -- log n levels of splitting, n work merging each level."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = linearithmic_time(arr[:mid])
    right = linearithmic_time(arr[mid:])
    return _merge(left, right)


def _merge(left, right):
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# 5. QUADRATIC -- O(n^2)
def quadratic_time(arr):
    """Bubble Sort -- every element compared against every other element."""
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# 6. CUBIC -- O(n^3)
def cubic_time(matrix_a, matrix_b):
    """Naive square matrix multiplication -- three nested loops."""
    n = len(matrix_a)
    result = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                result[i][j] += matrix_a[i][k] * matrix_b[k][j]
    return result


# 7. EXPONENTIAL -- O(2^n)
def exponential_time(n):
    """Naive recursive Fibonacci -- each call spawns 2 more calls."""
    if n <= 1:
        return n
    return exponential_time(n - 1) + exponential_time(n - 2)


# ---------------------------------------------------------------------
# DEMO: watch the actual runtime EXPLODE as complexity class increases
# ---------------------------------------------------------------------
if __name__ == "__main__":
    small = list(range(20))

    print("All seven functions, smallest to largest growth rate:\n")

    print(f"1. Constant O(1)        constant_time()      -> {constant_time(small)}")
    print(f"2. Logarithmic O(log n) logarithmic_time()    -> index {logarithmic_time(small, 15)}")
    print(f"3. Linear O(n)          linear_time()         -> sum {linear_time(small)}")
    print(f"4. Linearithmic O(nlogn) linearithmic_time()  -> sorted (first 5) {linearithmic_time(small)[:5]}")
    print(f"5. Quadratic O(n^2)     quadratic_time()      -> sorted (first 5) {quadratic_time(small)[:5]}")

    tiny_matrix = [[1, 2], [3, 4]]
    print(f"6. Cubic O(n^3)         cubic_time()          -> {cubic_time(tiny_matrix, tiny_matrix)}")

    start = time.perf_counter()
    result = exponential_time(25)
    elapsed = time.perf_counter() - start
    print(f"7. Exponential O(2^n)   exponential_time(25)  -> {result}  ({elapsed:.4f} sec)")

    print("""
NOTICE:
    Functions 1-6 finish almost instantly, even though their code LOOKS
    similar in length. Function 7 (exponential) takes noticeably longer
    even for a small input like n=25 -- and would become UNUSABLE for
    n=50. This is exactly why choosing a good algorithm matters more
    than a fast computer: no amount of hardware saves you from O(2^n).
""")
