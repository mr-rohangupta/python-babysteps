profile = {
    "Name": "Rohan",
    "age": 37,
    "sports": "Cricket"
}
print("Dictionary using curly braces :", profile)

#Dictionary creation using dict function
profile_dict = dict(name = "Sohan", age = 22, sports = "Chess")
print("Profile is ", profile_dict)

#Accessing values using square brackets
name = profile_dict["name"]
print("Name fetched from profile :",name)

# Accessing values using the get() method
age = profile_dict.get("age")
print("Age Fetched using get function ",age)

# Modifying an existing key-value pair
profile_dict["name"] = "Rajiv"
print("Name after change modifying",profile_dict)

# Removing an item using the del statement
del profile_dict["name"]

# Removing an item using the pop() method
sports = profile_dict.pop("sports")

print("Profile dict :", profile_dict)
