student_info = {
    "name" : "Alex",
    "age" : 22,
    "sports" : "Cricket",
    "year" : 1989
}

for key in student_info:
    print('Key :', key + ' Value :', student_info[key])



for value in student_info.values():
    print('Values :', value)


for key,value in student_info.items():
    print('Key :', key + " Value :", value)