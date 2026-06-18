person = {
    "name": "Rohan",
    "age": 36,
    "address": "Nagpur"
}

person.update({
    "name": "Sohan",
    "age": 38,
    "address": "Kanpur"
})

print("Person Details :",person)

if(person["age"] == 38):
    print("Yes you can do it")
else:
    print("No You cannot")
