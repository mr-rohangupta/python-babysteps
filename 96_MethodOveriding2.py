class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def getName(self):
        return self.name
    
    def getSalary(self):
        return self.salary
    
class SalesOfficer(Employee):
    def __init__(self,name,salary,incentive):
        super().__init__(name,salary)
        self.incentive = incentive
    
    def getSalary(self):
        return self.salary + self.incentive
    

e1 = Employee("Rajesh", 90000)
print("Total Salary for {} is : Rs. {}".format(e1.getName(),e1.getSalary()))
s1 = SalesOfficer("Rohan",400000, 50000)
print("Total Salary for {} is Rs. {}".format(s1.getName(), s1.getSalary()))