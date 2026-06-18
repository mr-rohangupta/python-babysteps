class Employee:

    #Common base for all employees
    empCount = 0

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        Employee.empCount += 1

    def displayCount(self):
        print("Total Employee %d" % Employee.empCount)

    def displayEmployee(self):
        print("Name of Employee :", self.name, "and Its Salary is", self.salary)

emp1 = Employee("Rohan", 400000)

emp2 = Employee("Shyam", 20000)

emp1.displayEmployee()

emp2.displayEmployee()

print("Total Number of Employees ", Employee.empCount)