try:

    file = open("Rohan.txt", 'r')
    content = file.read()
    print(content)   
except FileNotFoundError as e:
    print("File Not Found ",e)
else:
    print("File Read Operation Successful..")
finally:
    if 'file' in locals():
        file.close()
    print("File operation is complete")
    