def selectsort(arr):
    
    n = len(arr)

    for i in range(0, n):
        index_num = i

        for j in range(i+1, n):
            if arr[j] > arr[index_num]:

                index_num = j
        arr[i], arr[index_num] = arr[index_num], arr[i]

    return arr

ls = [4,1,3,9,7,8,9]

ans = selectsort(ls)

print(ans)

# T(n) 
# Best case, Worst case, Avg case = O(n^2)

# S(n) = O(1)