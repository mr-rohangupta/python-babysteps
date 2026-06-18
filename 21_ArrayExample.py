import array as arr

word = "WORD"
print("Original String ",word)

stringArray = arr.array('u',word)
print("After Conversion to Array", stringArray)

stringArray.insert(3,'L')

print("After Adding L", stringArray)