class Student:
    stdCount = 0

    def __init__(self, name, age):
        self.__name = name
        self.__age = age
        Student.stdCount += 2

    @staticmethod
    def showCount():
        print(Student.stdCount)

std1 = Student("Rohan", 37)
std2 = Student("Rajesh", 45)
std3 = Student("Brijesh", 25)

print("Number Of Students:")
Student.showCount()