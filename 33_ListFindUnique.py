L1 = [1,2,3,4,1,5,6,7,8,9,10,1,5,60]
L2 = []

for item in L1:
   if item not in L2:
      L2.append(item)
print('Items in L2 ', L2)