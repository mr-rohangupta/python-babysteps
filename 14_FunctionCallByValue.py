def testFunction(arg):
    print("Id passed inside the function is:",id(arg))

var = "Hello"
print ("Id before passing:",id(var))

testFunction(var)