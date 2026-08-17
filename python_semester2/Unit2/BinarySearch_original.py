
A = [1,2,3,4,7,12,55,78,100,200]

def BinarySearch(Array: list|tuple, n: int, search: any):

    low = 0 #Array start at 0 index
    high = n - 1

    while low <= high: 
        mid = int((low + high) // 2) #Floor Division -> int 

        if search == Array[mid]:
            return mid;

        elif search > Array[mid]:
            low = mid + 1
        
        else:

            high = mid - 1
    
    return 404  #Not found in Array

#Init Function
index_found = BinarySearch(A, len(A), search= 101)

if index_found == 404:
    print("Item not found!")
else:
    print(f"{A[index_found]} at Index: {index_found}")
