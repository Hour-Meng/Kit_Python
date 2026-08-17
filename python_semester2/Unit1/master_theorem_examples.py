"""
UNIT 1 - The Master Theorem (Divide-and-Conquer Recursion)
==============================================================
Some recursive functions don't just shrink n by 1 -- they DIVIDE the
problem into smaller pieces (this is the "divide and conquer" pattern
used heavily in Unit 2's Merge Sort and Binary Search). For these, we
use the MASTER THEOREM instead of plain substitution.

General form:
        T(n) = a * T(n / b) + f(n)

    a    = how many recursive calls are made
    n/b  = the size of each sub-problem (input divided by b)
    f(n) = the extra work done OUTSIDE the recursive calls
           (e.g. combining/merging results)

Compare f(n) against n^(log_b(a)):

    CASE 1: f(n) grows SLOWER  than n^(log_b a)  -> T(n) = O(n^(log_b a))
    CASE 2: f(n) grows the SAME as n^(log_b a)   -> T(n) = O(n^(log_b a) * log n)
    CASE 3: f(n) grows FASTER  than n^(log_b a)  -> T(n) = O(f(n))
"""


# =======================================================================
# CASE 1 EXAMPLE: T(n) = 8T(n/2) + n^2   ->  n^(log2 8) = n^3 grows faster than n^2
# =======================================================================
def case1_example(cube):
    """
    Toy divide-and-conquer over a cube split into 8 sub-cubes (a=8, b=2),
    with O(n^2) work done outside the recursive calls (f(n) = n^2).

    a = 8, b = 2  ->  n^(log2 8) = n^3
    f(n) = n^2  grows SLOWER than n^3   ->  CASE 1
    T(n) = O(n^3)
    """
    n = len(cube)
    if n <= 1:
        return cube
    # (In a real algorithm this would recurse into 8 sub-cubes.
    #  Kept as a conceptual example -- the key part is the recurrence.)
    return cube


# =======================================================================
# CASE 2 EXAMPLE: T(n) = 2T(n/2) + n   ->  Merge Sort's recurrence
# =======================================================================
def merge_sort(arr):                                  #T(n)
    if len(arr) <= 1:                                  #1
        return arr                                     #1
    mid = len(arr) // 2                                #1
    left = merge_sort(arr[:mid])                       #T(n/2)
    right = merge_sort(arr[mid:])                      #T(n/2)
    return _merge(left, right)                         #O(n)  <- the merge step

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

"""
T(n) = 2T(n/2) + n

a = 2, b = 2  ->  n^(log2 2) = n^1 = n
f(n) = n      grows the SAME as n^1   ->  CASE 2
T(n) = O(n log n)

This is exactly why Merge Sort (studied fully in Unit 2) runs in
O(n log n) -- 2 sub-problems of half the size, plus O(n) work to merge
them back together at every level.
"""


# =======================================================================
# CASE 1 EXAMPLE (real code): T(n) = T(n/2) + O(1)  ->  Binary Search
# =======================================================================
def binary_search(arr, target, low=0, high=None):     #T(n)
    if high is None:                                   #1
        high = len(arr) - 1                             #1
    if low > high:                                     #1
        return -1                                       #1
    mid = (low + high) // 2                             #1
    if arr[mid] == target:                              #1
        return mid                                       #1
    elif arr[mid] < target:                             #1
        return binary_search(arr, target, mid + 1, high) #T(n/2)
    else:
        return binary_search(arr, target, low, mid - 1)  #T(n/2)

"""
T(n) = T(n/2) + 1

a = 1, b = 2  ->  n^(log2 1) = n^0 = 1
f(n) = 1      grows the SAME as n^0   ->  CASE 2 (constant work per level)
T(n) = O(log n)

(Only ONE recursive call happens per level -- the other half of the
array is simply discarded -- which is why Binary Search is O(log n)
instead of O(n log n).)
"""


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("merge_sort(data)   =", merge_sort(data), "     -> T(n)=2T(n/2)+n -> O(n log n)")

    sorted_data = sorted(data)
    index = binary_search(sorted_data, 43)
    print("binary_search(43)  = index", index, "        -> T(n)=T(n/2)+1   -> O(log n)")

    print("""
MASTER THEOREM QUICK REFERENCE
-------------------------------
T(n) = 8T(n/2) + n^2   ->  f(n) slower than n^3   ->  CASE 1  ->  O(n^3)
T(n) = 2T(n/2) + n      ->  f(n) equal to n^1      ->  CASE 2  ->  O(n log n)   (Merge Sort)
T(n) = T(n/2)  + 1       ->  f(n) equal to n^0      ->  CASE 2  ->  O(log n)     (Binary Search)
T(n) = T(n/2)  + n^2     ->  f(n) faster than n^0    ->  CASE 3  ->  O(n^2)
""")
