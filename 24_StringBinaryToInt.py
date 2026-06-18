myString = '1010'

def strtoint(myString):
    for i in myString:
        if i not in '10': return 'Error String with NonBinary Character'
    num = int(myString,2)
    return num

print('binary: {} integer: {}'.format(myString,strtoint(myString)))
