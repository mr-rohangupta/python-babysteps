original_dict = {
    "name": "Rohan"
}
print("Original Dictionary is ", original_dict)
#Shallow copy using copy method
shallow_copy_dict = original_dict.copy()

shallow_copy_dict["name"] = "Rohit"
print("Shallow Copy Dictionary is ", shallow_copy_dict)

original_dict_2 = {
    "city": "Nagpur",
    "skills": ["Java", "C"]
}
print("Original dict ",original_dict_2)

shallow_copy_dict_2 = dict(original_dict_2)

original_dict_2["skills"].append("C#")

print("Original dict 2 ", original_dict_2)



