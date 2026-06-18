class InvalidAgeError(Exception):
    def __init__(self, age, message = "Age must be between 18 and 100"):
        self.age = age
        self.message = message
        super().__init__(self.message)

def set_age(age):
    if age < 18 or age > 100:
        raise InvalidAgeError(age)
    else:
        print(f"Age is set to ", age)

try:
    set_age(11)
except InvalidAgeError as invalid:
    print(f"Invalid Age: {invalid.age}. {invalid.message}")