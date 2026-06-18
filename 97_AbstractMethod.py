from abc import ABC, abstractmethod

class BaseAbstractClass(ABC):

    @abstractmethod
    def methodAbstract(self):
        print("Abstract Method")
        return
    
    def concreteMethod(self):
        print("Concrete Method")

class DerivedClass(BaseAbstractClass):
    def methodAbstract(self):
        return super().methodAbstract()
    
obj = DerivedClass()
obj.methodAbstract()
obj.concreteMethod()