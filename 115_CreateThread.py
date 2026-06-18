from threading import Thread

def addition_of_numbers(i,y):
    result = i + y
    print("Addition of {} + {} = {}".format(i,y,result))

def cube(x):
    result = x * x * x
    print("Cube of {} is {}".format( x, result))

def basic_function():
    print("Basic function is running concurrently ..")

Thread(target= addition_of_numbers, args=(2,4)).start()
Thread(target=cube, args=(9,)).start()
Thread(target=basic_function).start()