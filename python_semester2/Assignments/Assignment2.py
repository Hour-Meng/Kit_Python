class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

# ("Sokha", 78), ("Dara", 92), ("Bopha", 65),
# ("Rith", 88), ("Chan", 73), ("Vanna", 95)

student_ls = [("Sokha", 78), ("Dara", 92), ("Bopha", 65),("Rith", 88), ("Chan", 73), ("Vanna", 95)]

class LinkedList:
    def __init__(self):
        self.head = None


    def add(self, value):
        
        new_node = Node(value)

        if not self.head:
            self.head = new_node
            return

        curr = self.head

        while curr.next:
            curr= curr.next

        

        curr.next = new_node


    def display(self):

        if not self.head:
            return print(None)

        curr = self.head

        while curr:
            print(curr.value[0],":", curr.value[1], end = " --> ")
            curr = curr.next
        print(None)

    def get_length(self):
        amount = 0
        curr = self.head

        while curr:
            amount += 1
            curr = curr.next

        return amount

    def bubble_sort(self):

        if not self.head or not self.head.next:
            return # list is empty or contain only 1 element


        swapped = True

        while swapped:
            swapped = False
            curr = self.head

            while curr.next:

                if curr.value[1] < curr.next.value[1]:
                    curr.value, curr.next.value = curr.next.value, curr.value
                    swapped = True

                curr = curr.next



        return self.head

    def search_name(self, score: int):
        curr = self.head

        while curr:
            if curr.value[1] == score:
                return f"{curr.value[0]} : {curr.value[1]}"
            else:
                curr = curr.next

        return None # if it couldn't find any then it return None


# Task 1

ll = LinkedList()

# append all of the data to the linked list
ll.add(("Sokha", 78))
ll.add(("Dara", 92))
ll.add(("Bopha", 65))
ll.add(("Rith", 88))
ll.add(("Chan", 73))
ll.add(("Vanna", 95))
ll.display()


# Task 2

# I will use bubble sort algorithm for this
# Time complexity is O(n^2) because it has to loop n times

ll.bubble_sort()
ll.display()



# Task 3

print(ll.search_name(88))

# Binary search can be use for linked list, but it's not optimal /  efficient because of the lack of randomness in linked list unlike an array

"""

Task 4 — Analysis  (5 marks)
In 3–4 sentences, answer the following in a comment or a separate text box:
Why is binary search inefficient on a standard linked list, even when the data is already sorted?
Hint: think about how you reach the middle element of a linked list compared to a Python list (array).

"""


# Binary search is inefficient on a standard linked list, even when the data is already sorted because of linked list has random access.
# This mean that it can access to the middle index instantly, unlike linked list where it has to travel to each node one by one till it reach that specific node.