digits = [str(x) for x in range(10)]
myString = 'He34llo Py234th8989on !'
chars = []
for x in myString:
    if x not in digits:
        chars.append(x)
newString = ''.join(chars)
print('New String ', newString)  