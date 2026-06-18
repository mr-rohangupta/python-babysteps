class MyClass:
    def __init__(self):
        self.__private_var = "I am a totally private Method"

    def Show_private_method(self):
        return self.__private_var
    
obj = MyClass()
print(obj._MyClass__private_var)