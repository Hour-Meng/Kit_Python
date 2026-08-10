capacity = stack = 5
arr = [0] * capacity

item = [10, 20, 50, 100, 500]


def push(arr: list, stack: int, data: int):

    if stack >= len(arr):
        print("Stack Overflow")

    else:
        arr[stack] = data
        stack += 1



def POP(arr: list):
    capacity = len(arr)

    if capacity <= 0:
        print("Stack underflow")

    else:
        num = arr.pop(capacity-1)
        capacity -= 1
        print(f"popped {num} \n")
        return arr


push(item, stack, 10)
POP(item)
POP(item)
POP(item)

print(item)