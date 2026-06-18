import collections

student = collections.namedtuple('Student',
                                 ['name', 'age','sex'])

S = student('Rohan', 37, 'Male')

list1 = ['Sohan', 99, 'Male']

di = {'name': 'Mohan', 'age': 30, 'sex': 'Male'}

print(student(**di))