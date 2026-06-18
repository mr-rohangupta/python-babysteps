import array as arr

intArray = arr.array('i', [12,33,44,3,2,55,5689])
print("Original Array: ", intArray)

#Reversing array using ::-1
revArray = intArray[::-1]
print("Reversed Array: ", revArray)

listArray = intArray.tolist()

#Reversing using list and then again converting it back to array
listArray.reverse()
revArrayFromList = arr.array('i', listArray)
print("Rev Array From List ", revArrayFromList)

