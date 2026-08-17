""""def selection_sort(arr):
    n = len(arr)
    for i in range(n-1):    #skip last index because it will be sorted automatically
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]   # tuple swappind (a,b = b,a)
print(selection_sort([5,8,7,6,5]))   #can reuse the returned element anywhere"""  

"""result = selection_sort([5, 8, 7, 6, 5])
print
print(result[0])"""

"""sort(nums):
    for i in range(len(nums)):   #it includes last index because we want to sort the last element as well
        min_index = i
        for j in range(i + 1, len(nums)):
            if nums[j] < nums[min_index]:
                min_index = j
        temp = nums[i]                  #manual swapping with temp variable
        nums[i] = nums[min_index]
        nums[min_index] = temp
    print(nums)                         #print happens inside the function
nums = [5, 8, 7, 6, 5]
sort(nums)          #result is only printed we cannot reuse."""

def selection_sort(arr):
    n = len(arr)
    for i in range(n-1):    #skip last index because it will be sorted automatically
        min_index = i
        for j in range(i + 1, n):
            if arr[j] > arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]  # tuple swappind (a,b = b,a)
    return arr
print(selection_sort([5,8,7,6,5])) 
