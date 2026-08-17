arrs = [1, 2, 3, 4]

def binarySearch(arrs: list, n: int, key: int):

    """
    Return index of Search item if found, else -1 Not Found
    """
    low = 0
    high = n - 1          

    while low <= high:
        mid = (low + high) // 2   #Use Floor Div for Int value

        if key == arrs[mid]:
            return mid
        elif key < arrs[mid]:
            high = mid - 1
        else:
            low = mid + 1  
    return -1  

index = binarySearch(arrs, 4, key=6)
print(index)  # Output: 2
