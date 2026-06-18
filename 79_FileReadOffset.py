#Open a file in read write mode
fileOpen = open('sample.txt' , 'w+')

#Write to file the initial things
fileOpen.write("This is a rat race")

#Go to specific position as we need to append next
fileOpen.seek(10,0)

#Open file and read 3 characters
data = fileOpen.read(3)

print('Data reading from 10th position ',data)

fileOpen.seek(10,0)

#Override rat to cat
fileOpen.write('cat')

fileOpen.seek(0,0)

data = fileOpen.read()

print('Updated File Content :',data)

fileOpen.close()

