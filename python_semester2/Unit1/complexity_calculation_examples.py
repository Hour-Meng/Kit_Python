"""
UNIT 1 - Time Complexity Calculation: Worked Examples
========================================================

Each function below is annotated line-by-line with how many times that
line executes, using the same style as your recursion examples
(#1, #n, #n+1 ...). Read the comments top to bottom, then check the
final complexity written at the bottom of each function.
"""


# ---------------------------------------------------------------------
# EXAMPLE 1: Single loop -> O(n)
# ---------------------------------------------------------------------
def single_loop(n):
    total = 0                  # 1
    for i in range(n):         # n+1  (n times true, 1 time false to exit)
        total += i              # n
    return total                # 1
# Total = 1 + (n+1) + n + 1 = 2n + 3  ->  drop constants  ->  O(n)


# ---------------------------------------------------------------------
# EXAMPLE 2: Two SEPARATE loops (not nested) -> still O(n)
# ---------------------------------------------------------------------
def two_separate_loops(n):
    for i in range(n):         # n+1
        print(i)                 # n
    for j in range(n):         # n+1
        print(j)                 # n
    return
# Total = 2(n+1) + 2n = 4n + 2  ->  O(n)
# NOTE: back-to-back loops ADD, they don't multiply.


# ---------------------------------------------------------------------
# EXAMPLE 3: Nested loop (same bound n) -> O(n^2)
# ---------------------------------------------------------------------
def nested_loop(n):
    count = 0                        # 1
    for i in range(n):               # n+1
        for j in range(n):           # n * (n+1)
            count += 1                 # n * n
    return count
# Total = 1 + (n+1) + n(n+1) + n^2 = 2n^2 + 2n + 2  ->  O(n^2)
# NOTE: a loop INSIDE a loop MULTIPLIES their costs.


# ---------------------------------------------------------------------
# EXAMPLE 4: Triple nested loop -> O(n^3)
# ---------------------------------------------------------------------
def triple_nested_loop(n):
    count = 0
    for i in range(n):           # n
        for j in range(n):       # n * n
            for k in range(n):   # n * n * n
                count += 1
    return count
# Total steps proportional to n * n * n = n^3  ->  O(n^3)


# ---------------------------------------------------------------------
# EXAMPLE 5: Loop that HALVES each time -> O(log n)
# ---------------------------------------------------------------------
def halving_loop(n):
    count = 0
    i = n
    while i > 1:            # how many times can n be halved before
        i = i // 2            # reaching 1?  -> log2(n) times
        count += 1
    return count
# If n = 16: 16 -> 8 -> 4 -> 2 -> 1  =  4 steps  =  log2(16)
# Total = O(log n)


# ---------------------------------------------------------------------
# EXAMPLE 6: Loop over n, but inner loop halves -> O(n log n)
# ---------------------------------------------------------------------
def n_log_n_loop(n):
    count = 0
    for i in range(n):           # runs n times
        j = n
        while j > 1:              # runs log(n) times, EVERY outer pass
            j = j // 2
            count += 1
    return count
# Outer loop (n) * inner loop (log n)  ->  O(n log n)
# This is exactly the pattern behind Merge Sort's complexity (Unit 2).


# ---------------------------------------------------------------------
# EXAMPLE 7: Loop bound depends on i (triangular loop) -> still O(n^2)
# ---------------------------------------------------------------------
def triangular_loop(n):
    count = 0
    for i in range(n):           # n
        for j in range(i):       # 0 + 1 + 2 + ... + (n-1)
            count += 1
    return count
# Inner loop total iterations = 0+1+2+...+(n-1) = n(n-1)/2
# Drop constants and lower-order terms  ->  O(n^2)
# (Common trap: students often misclassify this as O(n) because the
#  inner loop "looks smaller" -- but the SUM of 1..n is still O(n^2).)


if __name__ == "__main__":
    n = 8
    print(f"single_loop({n})           = {single_loop(n)}         -> O(n)")
    print(f"nested_loop({n})           = {nested_loop(n)}        -> O(n^2)")
    print(f"triple_nested_loop({n})    = {triple_nested_loop(n)}       -> O(n^3)")
    print(f"halving_loop({n})          = {halving_loop(n)}          -> O(log n)")
    print(f"n_log_n_loop({n})          = {n_log_n_loop(n)}         -> O(n log n)")
    print(f"triangular_loop({n})       = {triangular_loop(n)}         -> O(n^2)")

    print("""
QUICK REFERENCE -- spotting the pattern in code:
  - One loop, 1..n                       -> O(n)
  - Loop inside a loop, both size n       -> O(n^2)
  - Three nested loops, all size n        -> O(n^3)
  - Loop that divides its counter by 2    -> O(log n)
  - Outer loop (n) * inner halving loop   -> O(n log n)
  - Triangular / staircase nested loop    -> O(n^2)  (not O(n)!)
""")
