

def recursiveTwo(n): #T(n)

    if n > 0: #1

        for i in range(n): #n+1
            print(i+1)     #n
        
        recursiveTwo(n-1)  #T(n-1)


recursiveTwo(3)
"""
T(n) = T(n-1) + 2n + 2
"""