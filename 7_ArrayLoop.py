import array as arr

array1 = arr.array('i', [10,20,30,40,50])

# for loop in array
for i in array1:
    print("Ith Element ",i)

for index, value in enumerate(array1):
    print("Index and Value is") 