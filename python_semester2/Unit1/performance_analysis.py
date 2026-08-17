"""
UNIT 1 - Performance Analysis and Measurement
================================================

Two things we always analyze for an algorithm:

    TIME COMPLEXITY  -> how the number of OPERATIONS grows with input size
    SPACE COMPLEXITY -> how much EXTRA MEMORY the algorithm needs

And for time complexity specifically, we usually describe THREE cases:

    BEST CASE    -> the fewest operations possible   (lower bound,  Ω)
    WORST CASE   -> the most operations possible      (upper bound,  O)
    AVERAGE CASE -> the expected operations over all possible inputs
"""

import time
import random


# ---------------------------------------------------------------------
# PART 1: TIME COMPLEXITY -- Best / Average / Worst Case
# Case study: Linear Search
# ---------------------------------------------------------------------
def linear_search(arr, target):
    steps = 0
    for value in arr:
        steps += 1
        if value == target:
            return steps
    return steps


def demo_best_average_worst():
    arr = list(range(1, 1001))    # 1000 elements

    best_steps = linear_search(arr, 1)          # target is first  -> Ω(1)
    worst_steps = linear_search(arr, 1001)      # target is absent -> O(n)

    # Average case: try many random targets and average the steps taken
    trials = 500
    total_steps = 0
    for _ in range(trials):
        target = random.choice(arr)
        total_steps += linear_search(arr, target)
    average_steps = total_steps / trials

    print("Linear Search on 1000 elements:")
    print(f"  Best case  : {best_steps} step(s)          ->  Ω(1)")
    print(f"  Average case: ~{average_steps:.0f} steps (measured)  ->  Θ(n)")
    print(f"  Worst case : {worst_steps} steps           ->  O(n)")
    print()


# ---------------------------------------------------------------------
# PART 2: SPACE COMPLEXITY -- extra memory used, not counting the input
# Case study: Fibonacci, iterative vs. recursive
# ---------------------------------------------------------------------
def fibonacci_recursive(n):
    """
    Each recursive call adds a new frame to the CALL STACK.
    The deepest the stack ever gets is n frames.

    Time Complexity : O(2^n)   (see seven_functions.py, exponential_time)
    Space Complexity: O(n)     -> proportional to the recursion depth
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_iterative(n):
    """
    Uses only two variables no matter how large n gets.

    Time Complexity : O(n)
    Space Complexity: O(1)   -> constant extra memory
    """
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def demo_space_complexity():
    print("Fibonacci(20): comparing space complexity")
    print(f"  Recursive version -> uses O(n) stack space -> result {fibonacci_recursive(20)}")
    print(f"  Iterative version -> uses O(1) extra space -> result {fibonacci_iterative(20)}")
    print("  Both give the SAME answer, but the iterative version scales")
    print("  to much larger n without risking a stack overflow.\n")


# ---------------------------------------------------------------------
# PART 3: EMPIRICAL MEASUREMENT -- timing an algorithm as n grows
# ---------------------------------------------------------------------
def measure_growth(func, sizes):
    """
    Runs `func` on lists of increasing size and prints how the actual
    wall-clock time grows -- a hands-on way to VERIFY a Big-O claim.
    """
    print(f"Empirical timing for {func.__name__}:")
    for n in sizes:
        arr = list(range(n))
        start = time.perf_counter()
        func(arr)
        elapsed = time.perf_counter() - start
        print(f"  n = {n:>7,}  ->  {elapsed:.6f} sec")
    print()


def linear_sum(arr):
    total = 0
    for value in arr:
        total += value
    return total


def quadratic_pairs(arr):
    count = 0
    for i in arr:
        for j in arr:
            count += 1
    return count


if __name__ == "__main__":
    demo_best_average_worst()
    demo_space_complexity()

    measure_growth(linear_sum, [1_000, 10_000, 100_000, 1_000_000])
    print("  -> doubling n roughly DOUBLES the time  ->  confirms O(n)\n")

    measure_growth(quadratic_pairs, [200, 400, 800, 1600])
    print("  -> doubling n roughly QUADRUPLES the time  ->  confirms O(n^2)")
