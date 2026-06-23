def deduction(n):

    if n > 0:
        print(n)
        deduction(n-1)
    

h1 = deduction(4)

print(h1)
