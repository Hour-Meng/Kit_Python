"""
T(n) = 2n + 1
O(n) = n
"""
# for i in range(4): #n+1
#     print(i+1)     #n

#Recursive Function in action
def similarForLoop(n):
    if n > 0:
        print(n)
        similarForLoop(n+1) #This is Recursive Spot


#Calling the Function
similarForLoop(1)

"""
T(n) = n + 1 
O(n) = n
"""

