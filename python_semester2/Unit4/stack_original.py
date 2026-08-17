class Stack:
    def __init__(self, capacity = 0):
        self.capacity = capacity
        self.stack = [None] * self.capacity
        self.top = -1
    def is_full (self):
        return self.top == self.capacity - 1
    def push(self, data):
        if self.is_full():
            print("StackOverflow!")
        else:
            self.top += 1
            self.stack[self.top] = data
            print (f"pushed : {data} -> Current Stack: {self.get_current_stack()}")
    
    def is_empty(self):
       return self.top == -1           
    def pop(self):
        if self.is_empty():
            print("stackUnderflow! The stack is empty.")
            return None
        else:
            removed_element = self.stack[self.top]
            self.stack[self.top] = None
            self.top -= 1
            print(f"Popped: {removed_element} -> stack : {self.get_current_stack()}")
            return removed_element                
            
            
    def pop_value(self, value):
        if self.is_empty():
            print("Stack is empty.")
            return None
        current = self.get_current_stack()
        if value not in current:
            print(f"{value} not found in stack.")
            return None
        index = current.index(value)
        for i in range(index, self.top):
            self.stack[i] = self.stack[i + 1]
        self.stack[self.top] = None
        self.top -= 1
        print(f"Removed {value} -> Current Stack: {self.get_current_stack()}")
        return value
        
    def get_current_stack(self):
        return self.stack[:self.top + 1]
    
my_stack = Stack(capacity=5)
my_stack.push(5)
my_stack.push(10)
my_stack.push(15)
my_stack.push(20)
my_stack.push(4)

my_stack.push(18)
print (f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop()  
print (f"Current Stack: {my_stack.get_current_stack()}")      

my_stack.pop_value(10)
print (f"Current Stack after removing 10: {my_stack.get_current_stack()}")
        
print (f"Current Stack: {my_stack.get_current_stack()}")


# ---------- REUSE 3: Undo history for a text editor ----------
undo_stack = Stack(capacity=10)
undo_stack.push("typed 'Hello'")
undo_stack.push("typed 'World'")
undo_stack.push("deleted 'World'")
print("Undo history:", undo_stack.get_current_stack())
print("Undo last action:", undo_stack.pop())


"""

# METHOD 1: Stack using the 'array' module
# The array module stores elements of the SAME type only (unlike list)
# Syntax: array.array(typecode, [initial_values])
# typecode 'i' = signed int, 'f' = float, 'd' = double, etc.

import array

class StackArrayModule:
    def __init__(self, typecode='i'):
        self.stack = array.array(typecode)

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        self.stack.append(data)
        print(f"Pushed: {data} -> Current Stack: {self.stack.tolist()}")

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        removed_element = self.stack.pop()  # removes from the end (top)
        print(f"Popped: {removed_element} -> Stack: {self.stack.tolist()}")
        return removed_element

    def pop_value(self, value):
        if self.is_empty():
            print("Stack is empty.")
            return None
        if value not in self.stack:
            print(f"{value} not found in stack.")
            return None
        self.stack.remove(value)  # removes first occurrence
        print(f"Removed {value} -> Current Stack: {self.stack.tolist()}")
        return value

    def get_current_stack(self):
        return self.stack.tolist()


# Demo
my_stack = StackArrayModule(typecode='i')  # 'i' = integers only
my_stack.push(5)
my_stack.push(10)
my_stack.push(15)
my_stack.push(20)
my_stack.push(4)
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop()
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop_value(10)
print(f"Current Stack after removing 10: {my_stack.get_current_stack()}")





# METHOD 2: Stack using a plain Python LIST (dynamic - the idiomatic Python way)
# No fixed capacity needed - list grows/shrinks automatically
# append() = push, pop() = pop -> both operate on the END of the list (O(1))

class StackList:
    def __init__(self):
        self.stack = []

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        self.stack.append(data)
        print(f"Pushed: {data} -> Current Stack: {self.stack}")

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        removed_element = self.stack.pop()
        print(f"Popped: {removed_element} -> Stack: {self.stack}")
        return removed_element

    def pop_value(self, value):
        if self.is_empty():
            print("Stack is empty.")
            return None
        if value not in self.stack:
            print(f"{value} not found in stack.")
            return None
        self.stack.remove(value)
        print(f"Removed {value} -> Current Stack: {self.stack}")
        return value

    def peek(self):
        if self.is_empty():
            return None
        return self.stack[-1]

    def get_current_stack(self):
        return self.stack


# Demo
my_stack = StackList()
my_stack.push(5)
my_stack.push(10)
my_stack.push(15)
my_stack.push(20)
my_stack.push(4)
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop()
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop_value(10)
print(f"Current Stack after removing 10: {my_stack.get_current_stack()}")



# METHOD 3: Stack using collections.deque
# deque = "double-ended queue" - can add/remove from BOTH ends efficiently (O(1))
# This is the officially RECOMMENDED way to implement a Stack in Python
# (faster and thread-safe compared to plain list for large stacks)

from collections import deque

class StackDeque:
    def __init__(self):
        self.stack = deque()

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, data):
        self.stack.append(data)  # add to the right end (top)
        print(f"Pushed: {data} -> Current Stack: {list(self.stack)}")

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        removed_element = self.stack.pop()  # remove from the right end (top)
        print(f"Popped: {removed_element} -> Stack: {list(self.stack)}")
        return removed_element

    def pop_value(self, value):
        if self.is_empty():
            print("Stack is empty.")
            return None
        if value not in self.stack:
            print(f"{value} not found in stack.")
            return None
        self.stack.remove(value)
        print(f"Removed {value} -> Current Stack: {list(self.stack)}")
        return value

    def peek(self):
        if self.is_empty():
            return None
        return self.stack[-1]

    def get_current_stack(self):
        return list(self.stack)


# Demo
my_stack = StackDeque()
my_stack.push(5)
my_stack.push(10)
my_stack.push(15)
my_stack.push(20)
my_stack.push(4)
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop()
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop_value(10)
print(f"Current Stack after removing 10: {my_stack.get_current_stack()}")


# METHOD 4: Stack using a LINKED LIST
# No array/list needed at all - built from Node objects and pointers
# push/pop happen at the HEAD - O(1), no shifting, no fixed capacity

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class StackLinkedList:
    def __init__(self):
        self.top_node = None

    def is_empty(self):
        return self.top_node is None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top_node
        self.top_node = new_node
        print(f"Pushed: {data} -> Current Stack: {self.get_current_stack()}")

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        removed_element = self.top_node.data
        self.top_node = self.top_node.next
        print(f"Popped: {removed_element} -> Stack: {self.get_current_stack()}")
        return removed_element

    def pop_value(self, value):
        if self.is_empty():
            print("Stack is empty.")
            return None
        current = self.top_node
        prev = None
        while current and current.data != value:
            prev = current
            current = current.next
        if current is None:
            print(f"{value} not found in stack.")
            return None
        if prev is None:
            self.top_node = current.next
        else:
            prev.next = current.next
        print(f"Removed {value} -> Current Stack: {self.get_current_stack()}")
        return value

    def get_current_stack(self):
        result = []
        temp = self.top_node
        while temp:
            result.append(temp.data)
            temp = temp.next
        return result  # top is first element in this list


# Demo
my_stack = StackLinkedList()
my_stack.push(5)
my_stack.push(10)
my_stack.push(15)
my_stack.push(20)
my_stack.push(4)
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop()
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop_value(10)
print(f"Current Stack after removing 10: {my_stack.get_current_stack()}")




# METHOD 5: Stack using queue.LifoQueue
# Python's 'queue' module provides LifoQueue -> a ready-made, thread-safe Stack class
# Commonly used in multi-threaded programs (producer-consumer problems, etc.)

import queue

class StackLifoQueue:
    def __init__(self, capacity=0):
        # maxsize=0 means infinite capacity, otherwise it acts as a fixed capacity
        self.stack = queue.LifoQueue(maxsize=capacity)

    def is_empty(self):
        return self.stack.empty()

    def is_full(self):
        return self.stack.full()

    def push(self, data):
        if self.is_full():
            print("StackOverflow!")
        else:
            self.stack.put(data)
            print(f"Pushed: {data} -> Current Stack: {self.get_current_stack()}")

    def pop(self):
        if self.is_empty():
            print("StackUnderflow! The stack is empty.")
            return None
        removed_element = self.stack.get()
        print(f"Popped: {removed_element} -> Stack: {self.get_current_stack()}")
        return removed_element

    def get_current_stack(self):
        # LifoQueue doesn't expose direct indexing, access internal deque for display purposes
        return list(self.stack.queue)


# Demo
my_stack = StackLifoQueue(capacity=5)
my_stack.push(5)
my_stack.push(10)
my_stack.push(15)
my_stack.push(20)
my_stack.push(4)

my_stack.push(18)  # triggers overflow
print(f"Current Stack: {my_stack.get_current_stack()}")

my_stack.pop()
print(f"Current Stack: {my_stack.get_current_stack()}")"""