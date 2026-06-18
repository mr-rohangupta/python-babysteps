import array as arr

unSortedArray = arr.array('i', [2,1,3,5,6,4,9,8,7])
for i in range(0,len(unSortedArray)):
    for j in range(i+1, len(unSortedArray)):
        if(unSortedArray[i] > unSortedArray[j]):
            temp = unSortedArray[i]
            unSortedArray[i] = unSortedArray[j]
            unSortedArray[j] = temp
print("Sorted Array using Bubble Sort :", unSortedArray)