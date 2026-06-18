import array as arr

intArray = arr.array('i', [10,20,304,50])

intArr = arr.array('i')

for i in range(len(intArray)-1,-1,-1):
    intArr.append(intArray[i])

print("Original Array :", intArray)

print("Array after reverse ", intArr)