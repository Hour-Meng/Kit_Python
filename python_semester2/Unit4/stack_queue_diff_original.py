from collections import deque

stack = []

stack.append(5)
stack.append(-1)
stack.append("name")
stack.append("a")
print("stack after push:", stack)

x = stack.pop(0)
y = stack.pop(0)
print(x,y)
print("Stack after pop:", stack)


queue = deque()   #it simply creates a empty container but it uses different dequeue (double ended queue from collection)
queue.append(5)
queue.append(-1)
queue.append("name")
queue.append("a")
print("queue after push:", queue)

x = queue.pop()
y = queue.popleft()
print(x,y)
print("queue after pop:", queue)
