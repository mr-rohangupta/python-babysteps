originalList = [1,2,3,4,5]
doubled_list = [(lambda x: x*2)(x) for x in originalList]
print(doubled_list)