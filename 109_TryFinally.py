try:
    fh = open("Rohan.txt", "w")
    try:
        fh.write("Writing few lines in Exception Document")
    finally:
        print("Going to close the file now")
        fh.close()
except IOError as ex:
    print("IO Error ", ex)
