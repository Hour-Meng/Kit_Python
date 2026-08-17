"""
UNIT 2 - Bucket Sort
======================
NOT covered in the files you uploaded -- added here to complete the
syllabus (Unit II lists Bucket Sort explicitly).

IDEA: Distribute elements into a number of "buckets" based on their
VALUE (not by comparing them to each other). Sort each bucket
individually (usually with Insertion Sort, since buckets are small),
then concatenate all buckets in order. Works best when input values
are UNIFORMLY spread across a known range.


FORMAL ALGORITHM (for values in the range [0, 1)):
-------------------------------------------------------
    BucketSort(A, N)
    1. Start
    2. Create N empty buckets: B[0], B[1], ..., B[N-1]
    3. Repeat Step 4 for each element X in A
    4.     Insert X into bucket B[ floor(N * X) ]
    5. Repeat Step 6 for each bucket B[i]
    6.     Sort B[i] individually (e.g. using Insertion Sort)
    7. Concatenate all buckets B[0], B[1], ..., B[N-1] in order
    8. Stop
"""


# ---------------------------------------------------------------------
# METHOD 1: Bucket Sort for floating-point values in [0, 1)
# (the classic textbook version)
# ---------------------------------------------------------------------
def bucket_sort_fractions(arr):
    """
    Time Complexity : O(n + k) average case (k = number of buckets),
                       O(n^2) worst case (all values land in ONE bucket)
    Space Complexity: O(n + k)
    Stable?         : Yes, if the bucket-sorting step is stable
    """
    n = len(arr)
    buckets = [[] for _ in range(n)]

    # Step 1: distribute elements into buckets based on their value
    for value in arr:
        bucket_index = int(n * value)          # value in [0,1) -> bucket 0..n-1
        buckets[bucket_index].append(value)

    # Step 2: sort each bucket individually (Insertion Sort is fine -- small lists)
    for bucket in buckets:
        _insertion_sort(bucket)

    # Step 3: concatenate all buckets in order
    result = []
    for bucket in buckets:
        result.extend(bucket)
    return result


def _insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# ---------------------------------------------------------------------
# METHOD 2: Bucket Sort generalized for ANY integer range (not just [0,1))
# ---------------------------------------------------------------------
def bucket_sort_integers(arr, bucket_count=5):
    """
    Extends Method 1 to work on ordinary integers by first scaling
    them into buckets based on the MIN and MAX of the actual data.

    Time Complexity : O(n + k) average case
    Space Complexity: O(n + k)
    """
    if not arr:
        return []

    minimum, maximum = min(arr), max(arr)
    value_range = (maximum - minimum) or 1          # avoid divide-by-zero
    buckets = [[] for _ in range(bucket_count)]

    for value in arr:
        # scale value into a bucket index from 0 to bucket_count-1
        index = int((value - minimum) * (bucket_count - 1) / value_range)
        buckets[index].append(value)

    result = []
    for bucket in buckets:
        _insertion_sort(bucket)
        result.extend(bucket)
    return result


# ---------------------------------------------------------------------
# METHOD 3: Bucket Sort with a printed view of the buckets themselves
# ---------------------------------------------------------------------
def bucket_sort_with_trace(arr, bucket_count=5):
    minimum, maximum = min(arr), max(arr)
    value_range = (maximum - minimum) or 1
    buckets = [[] for _ in range(bucket_count)]

    for value in arr:
        index = int((value - minimum) * (bucket_count - 1) / value_range)
        buckets[index].append(value)

    print("  Buckets before sorting each one:")
    for i, bucket in enumerate(buckets):
        print(f"    Bucket {i}: {bucket}")

    result = []
    for bucket in buckets:
        _insertion_sort(bucket)
        result.extend(bucket)

    print("  Final merged result:", result)
    return result


if __name__ == "__main__":
    fractions = [0.78, 0.17, 0.39, 0.26, 0.72, 0.94, 0.21, 0.12]
    print("Fractions:", fractions)
    print("Method 1 (classic [0,1) buckets) ->", bucket_sort_fractions(fractions))

    integers = [29, 25, 3, 49, 9, 37, 21, 43]
    print("\nIntegers:", integers)
    print("Method 2 (generalized buckets)   ->", bucket_sort_integers(integers))

    print("\nMethod 3 (traced):")
    bucket_sort_with_trace(integers)

    print("""
ALGORITHM ANALYSIS
---------------------
Best / Average Case : O(n + k)   -- k = number of buckets, when values are
                                     spread out evenly across the range
Worst Case            : O(n^2)    -- happens if ALL values fall into the
                                      SAME bucket (e.g. wildly uneven data),
                                      degrading to one big Insertion Sort
Space Complexity        : O(n + k)
Stable                    : Yes (as implemented here)

WHEN TO USE: Bucket Sort shines when input is UNIFORMLY distributed
over a known range (e.g. exam scores 0-100, sensor readings). It is
NOT a comparison sort -- it can beat the O(n log n) comparison-sort
lower bound because it uses the VALUES themselves to decide placement.
""")
