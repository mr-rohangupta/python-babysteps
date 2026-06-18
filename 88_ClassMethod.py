class Employee:

    empCount = 0

    def __init__(self, name,age):
        self.name = name
        self.age = age
        Employee.empCount +=1

    def showCount(self):
        print(self.empCount)

    counter = classmethod(showCount)

emp1 = Employee("Rohan",37)
emp2 = Employee("Bhawana", 30)
emp3 = Employee("Saatvik", 25)

emp1.showCount()
Employee.counter()