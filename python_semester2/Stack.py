class stack:
    def __init__(self, capacity = 0):
        self.capacity = capacity
        self.stack = [None]*self.capacity
        # this thing acts as a pointer
        self.top = -1

    def isFull(self):
        return self.top == self.capacity-1


    def push(self, data) :
        if self.isFull():
            print("Stack Overflow")
            

        else:
            self.top += 1
            self.stack[self.top] = data
            print(f"Pushed: {data} -> Current Stack: {self.get_current_stack()}")

    def get_current_stack(self):
        return self.stack[:self.top+1] # return the last index of the list that isn't None


    def POP(self):
        if not self.stack:
            return print(" Empty! ")

        return self.stack.pop()

    def peek(self):
        if not self.stack:
            return print("Empty!")

        return self.stack[-1]

    def show(self):

        print(self.stack)


    

my_stack = stack(5)
my_stack.push(10)
my_stack.push(20)
my_stack.push(90)
my_stack.push(80)
my_stack.push(100)
my_stack.push(200)

print(my_stack.peek())

print(my_stack.POP())
my_stack.POP()
my_stack.POP()
my_stack.POP()
my_stack.POP()
my_stack.POP()

my_stack.peek()
my_stack.show()