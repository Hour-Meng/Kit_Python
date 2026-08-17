"""
UNIT 1 - Time Complexity of Recursive Functions
==================================================
This file continues from recursive_2.py / similar_loop.py and covers the
main SHAPES of recursion you'll be asked to analyze: linear, binary,
tail, and recursion-with-a-loop-inside. Each function is annotated the
same way we did in class: every line is tagged with its own cost, then
the total is written as a recurrence relation T(n) underneath.
"""


# =======================================================================
# TYPE 1: LINEAR RECURSION  -- one recursive call per invocation
# =======================================================================
def factorial(n):                  #T(n)
    if n <= 1:                     #1
        return 1                   #1
    return n * factorial(n - 1)    #T(n-1) + 1

"""
T(n) = T(n-1) + 1        (one recursive call, constant work outside it)
     = T(n-2) + 1 + 1
     = T(n-3) + 1 + 1 + 1
     = ...
     = T(1) + (n-1)
     = O(n)               -> Linear recursion is always O(n) work total
                              and O(n) stack space (n frames deep)
"""


# =======================================================================
# TYPE 2: BINARY RECURSION -- two recursive calls per invocation
# =======================================================================
def fibonacci(n):                              #T(n)
    if n <= 1:                                 #1
        return n                               #1
    return fibonacci(n - 1) + fibonacci(n - 2) #T(n-1) + T(n-2) + 1

"""
T(n) = T(n-1) + T(n-2) + 1

Each call spawns 2 more calls, forming a binary tree of calls roughly
2 levels deep per unit of n.  Solving this recurrence gives:

     T(n) = O(2^n)         -> Exponential time (see seven_functions.py)
     Space Complexity = O(n)  -> the DEEPEST path down the call tree is
                                  only n frames, even though the TOTAL
                                  number of calls is exponential
"""


# =======================================================================
# TYPE 3: TAIL RECURSION -- the recursive call is the LAST operation
# =======================================================================
def factorial_tail(n, accumulator=1):          #T(n)
    if n <= 1:                                 #1
        return accumulator                     #1
    return factorial_tail(n - 1, n * accumulator)  #T(n-1)

"""
T(n) = T(n-1) + 1     -> still O(n) time, same as ordinary linear recursion

WHY IT'S CALLED "TAIL" recursion:
    The recursive call is the VERY LAST thing the function does --
    nothing happens after it returns. In languages like C or Scheme,
    a compiler can reuse the SAME stack frame for every call, giving
    O(1) space instead of O(n).

    NOTE FOR PYTHON: Python does NOT perform this optimization
    automatically, so factorial_tail() still uses O(n) stack space here
    -- but understanding the concept matters for the exam and for
    languages that DO optimize it.
"""


# =======================================================================
# TYPE 4: RECURSION WITH A LOOP INSIDE (like recursive_2.py's recursiveTwo)
# =======================================================================
def print_and_recurse(n):                 #T(n)
    if n > 0:                             #1
        for i in range(n):                #n+1
            print(i + 1)                    #n
        print_and_recurse(n - 1)          #T(n-1)

"""
T(n) = T(n-1) + 2n + 2      (matches the style used in recursive_2.py)

Solving by substitution:
     T(n) = T(n-1) + 2n + 2
          = T(n-2) + 2(n-1) + 2 + 2n + 2
          = T(n-3) + 2(n-2) + 2(n-1) + 2n + 3(2)
          = ...
          = T(0) + 2(1 + 2 + ... + n) + 2n
          = O(n^2)      -> the loop cost (O(n)) repeated across n
                            recursive levels gives a QUADRATIC total,
                            even though each individual call only does
                            "one loop" of work
"""


if __name__ == "__main__":
    print("factorial(5)      =", factorial(5), "        -> O(n) time, O(n) space")
    print("fibonacci(10)     =", fibonacci(10), "       -> O(2^n) time, O(n) space")
    print("factorial_tail(5) =", factorial_tail(5), "  -> O(n) time (O(n) space in Python)")

    print("\nprint_and_recurse(3) output (O(n^2) total steps):")
    print_and_recurse(3)

    print("""
SUMMARY TABLE
-------------
Linear recursion        (factorial)          T(n) = T(n-1) + c        -> O(n)
Binary recursion         (fibonacci)          T(n) = 2T(n-1) + c       -> O(2^n)
Tail recursion            (factorial_tail)    T(n) = T(n-1) + c        -> O(n)
Recursion + loop inside   (print_and_recurse) T(n) = T(n-1) + O(n)     -> O(n^2)
""")
