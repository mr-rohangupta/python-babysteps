class Student:
    def __init__(self):
        self.name = 'Rohan'
        self.subjects = self.subjects()
        return
    def show(self):
        print("Name :", self.name)
        self.subjects.display()

    class Subjects:
        def __init__(self):
            self.subject1 = "Physics"
            self.subject2 = "Chemistry"
            return
        def display(self):
            print("Subjects: ",self.subject1, self.subject2)

studentObjects = Student()
studentObjects.show()