class stack:
    def __init__(self, capacity = 0):
        self.capacity = capacity
        self.stack = [None]*self.capacity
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
        return self.stack[:self.top+1]


my_stack = stack(5)
my_stack.push(10)
my_stack.push(20)
my_stack.push(90)
my_stack.push(80)
my_stack.push(100)
my_stack.push(200)