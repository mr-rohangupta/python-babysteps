from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int
    percent: float

s1 = Student("Rohan", 37, 99.99)

print(s1)