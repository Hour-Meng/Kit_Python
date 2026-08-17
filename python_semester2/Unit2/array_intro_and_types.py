"""
UNIT 2 - Introduction to Arrays, and Types of Arrays
=======================================================
This extends ArrayComprehensionDSA_original.py (the CRUD demo we did in
class) with the TYPES of arrays from the syllabus, plus a correction
on one complexity comment from the original file.

WHAT IS AN ARRAY?
    A collection of elements, all the SAME type, stored in CONTIGUOUS
    memory, and accessed using an INDEX. Because the memory is
    contiguous and every element is the same size, the computer can
    jump straight to any position -- this is called RANDOM ACCESS.

TYPES OF ARRAYS
    1. One-Dimensional (1D)  -> a simple list:      [10, 20, 30]
    2. Two-Dimensional (2D)  -> a grid / matrix:     [[1,2],[3,4]]
    3. Multi-Dimensional     -> array of arrays of arrays ... (3D, 4D, ...)
    4. Static Array          -> fixed size, set at creation (e.g. C arrays)
    5. Dynamic Array         -> can grow/shrink at runtime (Python's list)
"""


# ---------------------------------------------------------------------
# TYPE 1: One-Dimensional Array (1D)
# ---------------------------------------------------------------------
def demo_1d_array():
    fruits = ["apple", "banana", "cherry", "durian"]
    print("1D Array:", fruits)
    print("  Element at index 2:", fruits[2], "-> O(1), direct random access")


# ---------------------------------------------------------------------
# TYPE 2: Two-Dimensional Array (2D) -- a grid / matrix
# ---------------------------------------------------------------------
def demo_2d_array():
    # A 3x3 grid, built as a list of lists
    grid = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    print("\n2D Array (matrix):")
    for row in grid:
        print(" ", row)
    print(f"  Element at row 1, col 2 -> grid[1][2] = {grid[1][2]}")
    print("  Accessing a 2D element is still O(1): two direct index jumps")


# ---------------------------------------------------------------------
# TYPE 3: Multi-Dimensional Array (3D example)
# ---------------------------------------------------------------------
def demo_3d_array():
    # Think of this as 2 "layers", each a 2x2 grid
    cube = [
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]],
    ]
    print("\n3D Array:", cube)
    print(f"  cube[1][0][1] = {cube[1][0][1]}  (layer 1, row 0, col 1)")


# ---------------------------------------------------------------------
# TYPE 4 vs 5: Static Array vs Dynamic Array
# ---------------------------------------------------------------------
def demo_static_vs_dynamic():
    print("\nStatic vs Dynamic Arrays")
    print("  Static  (e.g. C, Java's array[])   -> size fixed forever at creation")
    print("  Dynamic (Python's list, Java's ArrayList) -> resizes automatically")
    print("  Python's list is a DYNAMIC array: appending past capacity")
    print("  silently allocates a bigger block and copies everything over.")


# ---------------------------------------------------------------------
# CRUD OPERATIONS -- corrected complexity notes
# (See 01_Array/ArrayComprehensionDSA_original.py for the class version)
# ---------------------------------------------------------------------
def demo_crud_with_correct_complexity():
    fruits = ["apple", "banana", "cherry", "durian"]
    print("\nCRUD Operations on an Array, with CORRECT complexity")

    # READ by known index
    print("READ  fruits[2] =", fruits[2], " -> O(1)  (direct index access)")
    # NOTE: the original file's comment said "O(n) = 1" for this line --
    # that's a common mix-up. Reading BY INDEX is O(1). Reading by
    # SEARCHING FOR A VALUE (not knowing its index) is what's O(n).

    # READ by searching for a value (don't know the index)
    target = "cherry"
    for i, value in enumerate(fruits):
        if value == target:
            print(f"READ (search) found '{target}' at index {i} -> O(n)  (had to scan)")
            break

    # UPDATE by known index
    fruits[3] = "kiwi"
    print("UPDATE fruits[3] = 'kiwi' ->", fruits, " -> O(1)")

    # CREATE / INSERT at the end
    fruits.append("strawberry")
    print("APPEND 'strawberry' ->", fruits, " -> O(1) amortized")

    # CREATE / INSERT at the front or middle -- must shift everything after it
    fruits.insert(0, "mango")
    print("INSERT 'mango' at index 0 ->", fruits, " -> O(n)  (shifts every element right)")

    # DELETE from the end
    fruits.pop()
    print("POP last element ->", fruits, " -> O(1)")

    # DELETE from the front or middle -- must shift everything after it left
    fruits.pop(0)
    print("POP index 0 ->", fruits, " -> O(n)  (shifts every remaining element left)")


if __name__ == "__main__":
    demo_1d_array()
    demo_2d_array()
    demo_3d_array()
    demo_static_vs_dynamic()
    demo_crud_with_correct_complexity()

    print("""
QUICK REFERENCE -- Array Operation Complexities
-------------------------------------------------
Access by index          fruits[i]           O(1)
Search by value           value in fruits    O(n)
Update by index            fruits[i] = x      O(1)
Append at end                fruits.append(x) O(1) amortized
Insert at front/middle        fruits.insert(0,x) O(n)
Delete from end                 fruits.pop()     O(1)
Delete from front/middle         fruits.pop(0)   O(n)
""")
