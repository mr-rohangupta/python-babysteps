mySet = {1,2,3,4,5}

set_Iterator = iter(mySet)

while True:
    try:
        item = next(set_Iterator)
        print("Item ",item)
    except StopIteration:
        break