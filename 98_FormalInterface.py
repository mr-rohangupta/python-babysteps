from abc import ABC, abstractmethod

class FormalInteface(ABC):

    @abstractmethod
    def sayHello(self):
        print("Hello I am Interface")
        return

    @abstractmethod
    def sayHi(self):
        print("Hi I am Interface")
        return
    
class ConcreteClass(FormalInteface):

    def sayHello(self):
        print("Hello I am Implementation class")
        return 
    
    def sayHi(self):
        print("Hi I am Implementation class")

obj = ConcreteClass()

obj.sayHello()
obj.sayHi()