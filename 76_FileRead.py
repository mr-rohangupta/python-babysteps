with open('example.txt', 'r') as file:
    content = file.read()
    print('File Content is ',content)


with open('example.txt', 'r') as file:
    line = file.readline()
    while line:
        print(line, end='')
        line = file.readline()
        

with open('example.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        print(line, end='')