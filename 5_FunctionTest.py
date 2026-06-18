def testFunction(var):
    print("Id inside function", id(var))
    var+=1
    print("New object after increment" , var, id(var))

arg = 20
print("Id Before Passing", id(arg))
testFunction(arg)
print("Value after calling function", arg)