T1 = (10,20,30,40)

tupleList = list(T1)

newElements = [50,60,70]

for element in newElements:
    tupleList.append(element)

updatedTuple = tuple(tupleList)

print('Original tuple is ', T1)

print('Updated tuple is ', updatedTuple)