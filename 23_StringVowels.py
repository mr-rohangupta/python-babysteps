myString = "Hello How are you"
vowels = 'aeiou'
count = 0
for i in myString: 
    if i.lower() in vowels: count+=1
print("Vowels count is",count)