mySet = {1,2,3,4,5}
set_list = list(mySet)

for index, item in enumerate(set_list):
    print('Index [{}], Item [{}]', index, item)


mySetUsingSetFunction = set()
for i in range(5):
    mySetUsingSetFunction.add(i)
print("Ith Item ",i)