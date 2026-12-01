
menu = {
    "Burger": 85,
    "Fries": 45,
    "Drink": 30,
    "Chicken": 120
}

orders = {}

print("===== CANTEEN MENU =====")

for item, price in menu.items():
    print(item, "-", price)

number = int(input("\nEnter number of order attempts: "))

# ORDERING SYSTEM
for i in range(1, number + 1):

    print("\nOrder", i)

    item = input("Enter item name: ").title()

    if item not in menu:
        print("Item not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
        continue

    if item in orders:
        orders[item] += quantity
    else:
        orders[item] = quantity

# ORDER SUMMARY
print("\n===== ORDER SUMMARY =====")

for item, quantity in orders.items():
    print(item, "x", quantity)

# BILLING SYSTEM
total = 0

print("\n===== BILLING SUMMARY =====")

for item, quantity in orders.items():

    subtotal = menu[item] * quantity
    total += subtotal

    print(item, "x", quantity, "=", subtotal)

print("\nSubtotal:", total)

# DISCOUNT
discount = 0

if total >= 500:
    discount = total * 0.10

print("Discount:", discount)

final_total = total - discount

print("Final Total:", final_total)

# PAYMENT
if final_total > 0:

    payment = float(input("\nEnter payment: "))

    if payment < final_total:
        print("Insufficient payment!")
    else:
        change = payment - final_total

        print("\n===== RECEIPT =====")
        print("Total Amount:", final_total)
        print("Payment:", payment)
        print("Change:", change)

else:
    print("\nNo valid orders!")
