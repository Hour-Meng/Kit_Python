#Data Sets: List of Fruits
fruits = ["apple", "banana", "cherry", "durain"]

#Implement Linear Search
def LASearch(array: list, sizeArray: int, target: str | int):

    for i in range(sizeArray):
        #If the arr match with target, return index
        if (array[i] == target):
            return i 
    
    #If not match, return -1 flagged as Element Not found
    return -1

#Preparing Data Input
size_array = len(fruits) #Size array
search_item = "kiwi"

#Initize Linear Search Function
index = LASearch(fruits, size_array, search_item)
print(index)
