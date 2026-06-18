class PrivateMethodExample:
    def __init__(self):
        self.__private_var = "I am private variable"
    def __private_method(self):
        return "I am a private Method"
    def show_private(self):
        return self.__private_var + " and " + self.__private_method()
    
obj = PrivateMethodExample();

print(obj.show_private())