import array as arr

unsortedArray = arr.array("i", [23, 11, 44, 10, 9, 88, 123, 111])

unsortedList = unsortedArray.tolist()

unsortedList.sort()

sortedArray = ("i", unsortedList)

print("Sorted Array :", sortedArray)

sortedMethodArray = arr.array("i", [23, 11, 44, 10, 9, 88, 123, 111])

sortedMethodArray = sorted(sortedMethodArray)

print("Sorted Method Array ", sortedMethodArray)
