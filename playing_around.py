for i in range(1,6):
    for j in range(1, i+1):
        print(j, end = '\t')
    print()

def fibonnaci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonnaci(n-2) + fibonnaci(n-1)
    
print(fibonnaci(6))