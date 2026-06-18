var = "word"
print("Original String is ", var)
list1 = var.capitalize()
print("After Capitalizing ",list1)

list2 = list(list1)
list2.insert(5,'S')
print(list2)

var='  '.join(list2)

print('Modified String ',var)