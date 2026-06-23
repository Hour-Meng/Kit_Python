arr = [1,2,4,6,9,10,19,20,43]

# t refer to target

def binarySearch(arr: list, t: int):

    l = 0
    h = len(arr) -1

    while l <= h:
        mid = (l + h ) // 2
        
        if arr[mid] == t:
            result = ("found the target at index: ", mid)
            return result
        
        elif arr[mid] < t:
            l = mid + 1
        
        else:
            h = mid - 1
    
    return "Not found"


print(binarySearch(arr, 4))

