nested_dict = {
    "outer_key1" : {"innerKey1" : "innverValue1", "innerKey2": "innerValue2"},
    "outer_key2" : {"innerKey3" : "innverValue3", "innerKey2": "innerValue4"}
}

print("Nested Dictionary ", nested_dict)

nested_dict["outer_key1"]["innerKey5"] = "innervalue5"

print(nested_dict)