
def fibo(n):
    i = 0 
    a = 0
    b = 1
    temp = 0
    lst = []
    while i < n:
        lst.append(temp)
        temp = a + b
        a = b
        b = temp
        i = i + 1
    return lst

print(fibo(5))
