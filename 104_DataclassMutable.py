from dataclasses import dataclass, field
from typing import List

@dataclass
class Course:
    name: str
    students: List[str] = field(default_factory=list) #mutable default value

Course1 = Course("Maths")
Course2 = Course("Science", ["Rohan", "Bob"])
Course1.students.append("Rakesh")

print(Course1)
print(Course2)

