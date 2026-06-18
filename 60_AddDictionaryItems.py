person = {
    "name": "Rohan",
    "age":37
}

#Add using assignment operator
person["school"] = "MbConvent"

#Add using setDefault Operator
person.setdefault("college", "Sbcc")
print("Person ",person)

#After Deleting age using del
del person["age"]
print("Post Deletion ",person)

#After Deleting using pop
person.pop("school")
print("Person after poping ",person)

#Remove last item
person.popitem()
print("Person after final ", person)