tuple = (21,22,23,24,25,26)

indices = range(len(tuple))

for item in tuple:
    print('Using for loop each item ',item)

for i in indices:
    print('tuple[{}]: '.format(i), tuple[i])