set1 = {1,2,3,4}
set2 = {5,6,7,8}

result_set = set1 ^ set2
print("Result Set :", result_set)

#Difference Update
set1.difference_update(set2)
print("Result Set For Difference Update :", set1)

set4 = {9,10,11,12,16}
set5 = {13,14,15,16}
set6 = set4.intersection(set5)
print("Intersection Method :",set6)