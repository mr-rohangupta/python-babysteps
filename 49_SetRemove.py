mySet = {'Rohan', 'Physics', 15, 20}
mySet.remove('Physics')
print('Final Set :', mySet)

#Discard wont throw error if the item does not exist like remove method throw error
mySet.discard('p')

print('Elements after discard method :', mySet)