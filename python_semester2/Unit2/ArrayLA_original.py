"""
Algorithm:
1. Start
2. Set J = 0
3. Repeat steps 4 and 5 while J < N
4. IF laSearch[J] is equal ITEM THEN GOTO STEP 6
5. Set J = J +1
6. PRINT J, ITEM
7. Stop
"""

def linearArraySearch(array: list, n: int, target: int):

    for i in range(n):
        if(array[i] == target):

            return i
        
    #if the Array Index(i), Not found! return -1
    return -1


la_search_array = [1,2,3,4,5]

n_la_search = len(la_search_array)

search_item = 4

index = linearArraySearch(la_search_array, n_la_search, search_item)

if index != -1:
    print(f"Found! At Index: {index}")
else: 
    print("Not Found!")
