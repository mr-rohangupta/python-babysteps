import array as arr

array1 = arr.array('i', [1,2,4,5,6,7])

array2 = arr.array('i', [8,9,10,11,12])

#Merged Array using for loop
for i in range(0, len(array2)):
    array1.append(array2[i])

print("Merged Array using for loop:",array1)

#Now using + Operator

arrayToList1 = array1.tolist()

arrayToList2 = array2.tolist()

arrayToList3 = arrayToList1 + arrayToList2

arrayFinal = arr.array('i', arrayToList3)

print("Array Final using + :",arrayFinal)

array1.extend(array2)

print("Array merged using extend :", array1)

