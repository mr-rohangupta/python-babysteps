class Parent:
    parentAttr = 1000

    def __init__(self):
        print("Calling Parent Constructor")
        self.parentAttr = 1001
        print("Value after changes ",self.parentAttr)

    def parentMethod(self):
        print("Calling Parent Method")

    def setAttr(self, attr):
        Parent.parentAttr = attr

    def getAttr(self):
        print("Parent Attribute :",self.parentAttr)

class Child(Parent):

    def __init__(self):
        print("Child Constructor Called ")

    def childMethod(self):
        print("Calling Child Method")

#instance of Child
c = Child()

#Child calls its method
c.childMethod()

#Child calls parent method
c.parentMethod()

c.setAttr(56000)

c.getAttr()

p = Parent()

