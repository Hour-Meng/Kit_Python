class Queue:
    def __init__(self):
        self.queue = []

    # enqueue means add 
    def enqueue(self, element):

        self.queue.append(element)

    def dequeue(self):

        if self.isEmpty():
            return " Queue is empty "
        
        return self.queue.pop(0)

    # to see the top element
    def front(self):

        if self.isEmpty():
            return " Queue is empty "

        return self.queue[0]

    def size(self):
        return len(self.queue)

    def show(self):
        print(self.queue)

    def isEmpty(self):
        if not self.queue:
            return True
        
        return False


my_queue = Queue()
my_queue.enqueue(10)
my_queue.enqueue(20)

my_queue.dequeue()
my_queue.dequeue()
my_queue.dequeue()


print(my_queue.size())
my_queue.show()