"""
UNIT 1 - Asymptotic Notations: Big-O, Big-Omega, Big-Theta
=============================================================

Asymptotic notation describes how an algorithm's running time GROWS as
the input size n grows, ignoring constants and lower-order terms.

    Big-O      O(f(n))   ->  UPPER bound   -> "grows AT MOST this fast"
    Big-Omega  Ω(f(n))   ->  LOWER bound   -> "grows AT LEAST this fast"
    Big-Theta  Θ(f(n))   ->  TIGHT bound   -> "grows EXACTLY this fast"
                              (used only when best case == worst case,
                               asymptotically)

The clearest way to see the difference is a search algorithm whose
best case and worst case are NOT the same.
"""


# ---------------------------------------------------------------------
# Case study: Linear Search -- best, worst, and average case differ
# ---------------------------------------------------------------------
def linear_search(arr, target):
    """
    Scans left to right until target is found or the array ends.
    """
    comparisons = 0
    for i, value in enumerate(arr):
        comparisons += 1
        if value == target:
            return i, comparisons
    return -1, comparisons


def demo_linear_search_bounds():
    arr = list(range(1, 11))   # [1, 2, 3, ..., 10]

    # BEST CASE: target is the very first element -> 1 comparison
    _, best_cmp = linear_search(arr, 1)

    # WORST CASE: target is the last element (or missing) -> n comparisons
    _, worst_cmp = linear_search(arr, 10)

    print("Linear Search on a 10-element array")
    print(f"  Best case  comparisons = {best_cmp}   ->  Ω(1)   (lower bound)")
    print(f"  Worst case comparisons = {worst_cmp}  ->  O(n)   (upper bound)")
    print("  Because best-case Ω(1) != worst-case O(n), Linear Search does")
    print("  NOT have a single Big-Theta Θ() bound for the general case.\n")


# ---------------------------------------------------------------------
# Case study: Array Traversal -- best case == worst case -> has a Θ bound
# ---------------------------------------------------------------------
def traverse_all(arr):
    """
    Visits every element no matter what -- there is no early exit.
    """
    total = 0
    for value in arr:      # ALWAYS runs exactly n times
        total += value
    return total


def demo_theta_example():
    print("Full Array Traversal (summing every element)")
    print("  Best case  = n steps  (always, even if you get lucky)")
    print("  Worst case = n steps  (always)")
    print("  Because best == worst, we can say this runs in Θ(n).\n")


# ---------------------------------------------------------------------
# How to CALCULATE a Big-O from code: count operations, drop constants
# ---------------------------------------------------------------------
def sample_function(arr):
    x = arr[0]              # 1 operation                 -> O(1)
    for i in arr:            # runs n times
        print(i)              # 1 operation each          -> O(n)
    for i in arr:             # runs n times
        for j in arr:          # runs n times inside       -> O(n * n)
            print(i, j)
    return x

# Total steps = 1 + n + n^2
# Drop lower-order terms (1, n) and constants -> keep the fastest-growing term
# Big-O of sample_function = O(n^2)


if __name__ == "__main__":
    demo_linear_search_bounds()
    demo_theta_example()

    print("Rule of thumb for calculating Big-O from code:")
    print("  1. Count how many times each line executes, in terms of n")
    print("  2. Add up all the counts to get a total step formula")
    print("  3. Keep only the FASTEST-GROWING term")
    print("  4. Drop constant multipliers (3n -> n, not 'O(3n)')")
    print("\nsample_function(arr) above executes 1 + n + n^2 steps")
    print("  -> dominant term is n^2  ->  Big-O = O(n^2)")
