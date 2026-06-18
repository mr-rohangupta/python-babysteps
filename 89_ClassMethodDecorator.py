class Employee:

    empCount = 0

    def __init__(self, name,age):
        self.name = name
        self.age = age
        Employee.empCount +=1

    @classmethod
    def showCount(cls):
        print(cls.empCount)

    @classmethod
    def newEmployee(cls,name,age):
        return cls(name,age)


emp1 = Employee("Rohan",37)
emp2 = Employee("Bhawana", 30)
emp3 = Employee("Saatvik", 25)
emp4 = Employee.newEmployee("Sohan", 40)

Employee.showCount()