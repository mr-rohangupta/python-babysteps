comprehensionList = {x**2 for x in range(1,6)}
print(comprehensionList)

filterComprehensionSet = {x for x in range(1,11) if x % 2 ==0 }
print('Even Set is ', filterComprehensionSet)

nestedComprehensionSet = {(x,y) for x in range(1,3) for y in range(1,3)}
print('Nested Comprehension Set is ',nestedComprehensionSet)