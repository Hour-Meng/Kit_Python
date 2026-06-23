
# This array has an O(n) = 1

fruits = ["Banana", "Berry","Mango", "Coconut"] # sorted 

print(fruits[1]) # O(n) = 1 It will only run for one time to complete the task


# Linear search

def linearSearch(arr: list, size: int, target: str|int):

    for i in range(size):
        if arr[i] == target:
            return print(f"Found the target: {target} at index {i}")
        
        if arr[i] != target and i+1 == size:
           return print("Not found man, pack it up")



find = linearSearch(fruits, len(fruits), "Ba")

find

# Update 

fruits[1] = "Strawberry"
