def percent(phy, maths, maxMarks = 200):
    val = (phy + maths) *100/maxMarks;
    return val

phy = 60
maths = 70
result = percent(phy,maths)
print('Result is', result)

phy = 89
math = 78
result1 = percent(phy,math)
print('Result in 2nd iteration is', result1)