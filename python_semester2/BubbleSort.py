def bubbleSort(arr):
    n = len(arr)
    for i in range(0, n):
 
        for j in range(0, n - i -1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]


    
    return arr


ls = [1,9,3,2,4,5]
ls1 = [64, 34, 25, 12, 22]
ls2 = [1, 2, 3, 4, 5]
ls3 = [5, 4, 3, 2, 1]
ls4 = [3, 1, 3, 2, 8]
ls5 = [2,2,2,2,1,2,2,2]
print(bubbleSort(ls))
print(bubbleSort(ls1))
print(bubbleSort(ls2))
print(bubbleSort(ls3))
print(bubbleSort(ls4))
print(bubbleSort(ls5))

"""

Time:
best case: O(n)
Avg case: O(n^2)
Worst case: O(n^2)

Space:
O(1) --> best, worst, avg

"""