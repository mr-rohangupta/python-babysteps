import copy

original_dict = {
    "name": "Rohan"
}

deep_copy = copy.deepcopy(original_dict)

deep_copy["age"] = 37

print("Original Dict ", original_dict)
print("After Deep Copy ", deep_copy)