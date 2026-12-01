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

for i in range(1, number + 1):
    print("\nOrder", i)
    item = input("Enter item name: ").strip().title()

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

print("\n===== ORDER SUMMARY =====")
subtotal = 0

for item, quantity in orders.items():
    print(item, "x", quantity)
    subtotal += menu[item] * quantity

if subtotal >= 500:
    discount = subtotal * 0.10
else:
    discount = 0

total = subtotal - discount

print("\n===== BILLING SUMMARY =====")
print(f"Subtotal: {subtotal}")
print(f"Discount: {discount}")
print(f"Total: {total}")

if total > 0:
    payment = float(input("\nEnter payment amount: "))

    if payment < total:
        print("Insufficient payment!")
    else:
        change = payment - total
        print(f"Change: {change}")
