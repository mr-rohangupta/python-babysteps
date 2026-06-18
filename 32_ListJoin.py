L1 = [10,20,30,40]
L2=  [50,60,70,80]
joinedList = L1 + L2
print("Combined List ",joinedList)

L3 = [90,100,110,120]
L4 = [130,140,150,160]
joinedList = [item for sublist in [L3,L4] for item in sublist]
print("Joined List ",joinedList)

L5 = ['Rohan', 'Gupta', 35, 21]
L6 = ['Sachin', 'Itankar', 36,20]

for element in L6:
    L5.append(element)
print('Joined list ', L5)