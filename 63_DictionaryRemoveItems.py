numbers = {
    10: "Ten",
    20: "Twenty",
    30: "Thirty",
    40: "Fourty",
    50: "Fifty",
    60: "Sixty"
}

#Delete items using del
del numbers[10]
print("Numbers after del ",numbers)

#Delete items using pop 
numbers.pop(20)
print("Numbers after pop ",numbers)

#Delete items using popItem
numbers.popitem()
print("Numbers after popItem",numbers)

keys_to_remove = [30,40]
for key in keys_to_remove:
    numbers.pop(key,None)
print("Numbers after delete items", numbers)

numbers.clear()
print("Numbers cleared now with clear function")