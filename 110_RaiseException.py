def divide(a,b):
    if b == 0:
        raise ValueError("Cannot Divide By Zero")
    return a/b

try:
    result = divide(10/0)
except ValueError as error:
    print("Cannot Divide by Zero ",error)