Tuple1 = (1,2,3,4,5)

Tuple2 = (6,7,8,9,10)

joinedTuple = [item for subtuple in [Tuple1,Tuple2] for item in subtuple]

print(joinedTuple)