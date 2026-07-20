def insertion(arr):
    n = len(arr)

    for i in range(1, n):

        temp = arr[i]
        j = i - 1

        # we add j >= 0 because it act as a stop and tell that it has arrived at the end of the list
        while j >= 0 and temp < arr[j]:
            # to compare it to the left, till the left value is smaller than
            arr[j+1] = arr[j]
            j -= 1
        # move our temp to the next index
        arr[j+1] = temp

    return arr

ls = [3,2,1]

insertion(ls)

print(ls)