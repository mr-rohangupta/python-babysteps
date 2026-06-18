def calculate_total(*items):
    totalItems = 0
    for i in items:
        totalItems = totalItems + i
    return totalItems

result = calculate_total(1,2,3)
print("Result ",result)


def print_invoice(customer_name, **details):
    print(f"Invoice For ",customer_name)
    for key,value in details.items():
         print(f"{key} : {value}")

order_items = [250, 100, 75]   # Prices of products
total_amount = calculate_total(*order_items)   # Unpacking list
print("Total Amount:", total_amount)

order_details = {
    "Product": "Laptop",
    "Quantity": 1,
    "Price": total_amount,
    "Payment Method": "Credit Card"
}

print_invoice("Rohan", **order_details)
