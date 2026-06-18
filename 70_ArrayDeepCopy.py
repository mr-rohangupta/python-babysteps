import array as arr
import copy

array1 = arr.array('i', [10,20,30,40,50,60])

deepCopiedArray = copy.deepcopy(array1)

print(deepCopiedArray)