
menu = {
    "Burger": 85,
    "Fries": 45,
    "Drink": 30,
    "Chicken": 120
}

orders = {
    "Burger": 2,
    "Fries": 1,
    "Drink": 2
}

total = 0

print("===== BILLING SUMMARY =====")

for item, quantity in orders.items():
    subtotal = menu[item] * quantity
    total += subtotal

    print(item, "x", quantity, "=", subtotal)

print("\nSubtotal:", total)

discount = 0

if total >= 500:
    discount = total * 0.10

print("Discount:", discount)

final_total = total - discount

print("Total Amount:", final_total)

payment = float(input("\nEnter payment: "))

if payment < final_total:
    print("Insufficient payment!")
else:
    change = payment - final_total
    print("Change:", change)
