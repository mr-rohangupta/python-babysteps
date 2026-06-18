i = 2
while(i<25):
    j = 2
    while(j<=(i/j)):
        if not(i%j): break
        j+=1
        if(j>i/j):
            print(i, "is prime number")
    i+=1
print("Done")