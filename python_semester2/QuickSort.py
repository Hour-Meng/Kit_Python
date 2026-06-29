def partition(arr: list, low: int, high: int):

    pivot = arr[high]

    i = low - 1

    for j in range(low, high): # check all of the element in the array
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i] # swap the value of the index

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1
    

def quick_sort (arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi -1)
        quick_sort(arr, pi + 1, high)

arr = [1,9,4,6,3,8,2]

quick_sort(arr, 0, len(arr) -1)
print(arr)


