with open('ReadWrite.txt', 'w+') as file:

    file.write('This is a Read Write Operation')

    file.seek(14,0)

    file.read(5)

    file.seek(14,0)

    file.write('&')

    file.seek(0)

    line = file.readline()

    print("Final lines from file :", line)
