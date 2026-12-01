menu = {
    "Burger": 85,
    "Fries": 45,
    "Drink": 30,
    "Chicken": 120
}

orders = {
    "Burger": 3,
    "Fries": 3,
    "Chicken": 1,
    "Drink": 2
}

print("===== BILLING SUMMARY =====")
subtotal = 0

for item, quantity in orders.items():
    cost = menu[item] * quantity
    subtotal += cost
    print(f"{item} x {quantity} = {cost}")

if subtotal >= 500:
    discount = subtotal * 0.10
else:
    discount = 0

total = subtotal - discount

print(f"\nSubtotal: {subtotal}")
print(f"Discount: {discount}")
print(f"Total: {total}")

payment = float(input("\nEnter payment amount: "))

if payment < total:
    print("Insufficient payment!")
else:
    change = payment - total
    print(f"Change: {change}")menu = {
    "Burger": 85,
    "Fries": 45,
    "Drink": 30,
    "Chicken": 120
}

orders = {
    "Burger": 3,
    "Fries": 3,
    "Chicken": 1,
    "Drink": 2
}

print("===== BILLING SUMMARY =====")
subtotal = 0

for item, quantity in orders.items():
    cost = menu[item] * quantity
    subtotal += cost
    print(f"{item} x {quantity} = {cost}")

if subtotal >= 500:
    discount = subtotal * 0.10
else:
    discount = 0

total = subtotal - discount

print(f"\nSubtotal: {subtotal}")
print(f"Discount: {discount}")
print(f"Total: {total}")

payment = float(input("\nEnter payment amount: "))

if payment < total:
    print("Insufficient payment!")
else:
    change = payment - total
    print(f"Change: {change}")
