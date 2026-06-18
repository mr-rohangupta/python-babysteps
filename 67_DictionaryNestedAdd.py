student = {
    "rohan": {"age": 37, "major":"Computer Science"},
    "rakesh": {"age": 38, "major": "IT"}
}

student["rohan"]["minor"] = "maths"

print(student)

rohans_major = student.get("rohan").get("major")

print("Rohan's major ", rohans_major)

for student, details in student.items():
    for key,value in details.items():
        print("Item Details :", student, key, value)