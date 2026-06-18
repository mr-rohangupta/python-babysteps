def add(*args):
    s=0
    for i in args:
        s = s+i
    return s
result = add(10,2,3,4)
print("Sum is ",result)
