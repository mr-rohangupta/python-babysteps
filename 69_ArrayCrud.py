from array import *
array1 = array('i', [10,20,30,40,50])

#Inserting element in array
array1.insert(5,60)
print(array1)

#Removing element in array
array1.remove(50)
print(array1)

#merge Array
a = array('i', [10, 20])
b = array('i', [30, 40])

a.extend(b)

print("Combined merged array ",a)
