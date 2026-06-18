from collections import defaultdict

d = defaultdict(int)
print("Default Dict of Int looks like this : ",d)
#Incrementing the value for key a
d["a"] += 1
print("Default Dict after adding 1 looks like this : ",d)

l = defaultdict(list)
print("Default list looks like :",l)

l["b"] = "value"
print("After adding value it looks like ",l)
