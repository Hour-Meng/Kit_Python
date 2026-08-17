"""
UNIT 2 - Linear Search: Extra Variants
=========================================
Builds on ArrayLA_original.py and LinearSearchArray_original.py (the
class versions). Same algorithm, three additional implementation
STYLES worth knowing for the exam.

Algorithm (as written in class, ArrayLA_original.py):
    1. Start
    2. Set J = 0
    3. Repeat steps 4 and 5 while J < N
    4. IF laSearch[J] is equal ITEM THEN GOTO STEP 6
    5. Set J = J + 1
    6. PRINT J, ITEM
    7. Stop
"""


# ---------------------------------------------------------------------
# METHOD 1: Standard iterative linear search (what we did in class)
# ---------------------------------------------------------------------
def linear_search(arr, target):
    """
    Time Complexity : O(n) worst case, O(1) best case
    Space Complexity: O(1)
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# ---------------------------------------------------------------------
# METHOD 2: Recursive linear search
# ---------------------------------------------------------------------
def linear_search_recursive(arr, target, index=0):
    """
    Same idea as Method 1, but expressed recursively.

    Time Complexity : O(n)
    Space Complexity: O(n)  -> recursion uses n stack frames in the worst case
                               (worse than the iterative version's O(1)!)
    """
    if index >= len(arr):          # base case: ran off the end
        return -1
    if arr[index] == target:       # base case: found it
        return index
    return linear_search_recursive(arr, target, index + 1)


# ---------------------------------------------------------------------
# METHOD 3: Sentinel Linear Search -- removes the "index < n" check
# ---------------------------------------------------------------------
def linear_search_sentinel(arr, target):
    """
    Trick: temporarily place the target at the very end of the array
    (the "sentinel"). This guarantees the loop WILL find something,
    so we no longer need to check "have we run off the end?" on every
    iteration -- one less comparison per loop, which matters when n
    is huge.

    Time Complexity : O(n)   (same class, but fewer comparisons per step)
    Space Complexity: O(1)   (we restore the array afterward)
    """
    n = len(arr)
    last = arr[n - 1]              # remember the real last element
    arr[n - 1] = target            # plant the sentinel

    i = 0
    while arr[i] != target:
        i += 1

    arr[n - 1] = last              # restore the array

    if i < n - 1 or arr[n - 1] == target:
        return i if i < n - 1 else (n - 1 if last == target else -1)
    return -1


# ---------------------------------------------------------------------
# METHOD 4: Find ALL occurrences (not just the first)
# ---------------------------------------------------------------------
def linear_search_all_occurrences(arr, target):
    """
    Useful when duplicates exist and you need every matching index,
    not just the first one.

    Time Complexity : O(n)  -> still one full pass
    Space Complexity: O(k)  -> k = number of matches found
    """
    return [i for i, value in enumerate(arr) if value == target]


if __name__ == "__main__":
    numbers = [4, 2, 9, 4, 7, 4, 1]

    print("Array:", numbers, "\n")

    print("Method 1 (iterative)      : linear_search(9)              ->", linear_search(numbers, 9))
    print("Method 2 (recursive)      : linear_search_recursive(9)    ->", linear_search_recursive(numbers, 9))
    print("Method 3 (sentinel)       : linear_search_sentinel(9)     ->", linear_search_sentinel(numbers.copy(), 9))
    print("Method 4 (all occurrences): linear_search_all_occurrences(4) ->", linear_search_all_occurrences(numbers, 4))

    print("""
WHEN TO USE WHICH METHOD
--------------------------
Standard iterative   -> default choice, simplest, O(1) space
Recursive            -> teaches recursion, but wastes O(n) stack space
Sentinel              -> micro-optimization, fewer comparisons per loop
All occurrences        -> when duplicates matter, not just "found it once"
""")
