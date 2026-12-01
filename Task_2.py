menu = {
    "Burger": 85,
    "Fries": 45,
    "Drink": 30,
    "Chicken": 120
}

orders = {
    "Fries": 3,
    "Chicken": 1,
    "Drink": 2
}

print("===== RECEIPT / BILLING SUMMARY =====")

subtotal = 0

for item, quantity in orders.items():
    if item in menu:
        price = menu[item]
        item_total = price * quantity
        subtotal += item_total
        print(f"{item} x {quantity} = {item_total}")

print(f"\nSubtotal: {subtotal}")

discount = 0
if subtotal >= 500:
    discount = subtotal * 0.10
    print(f"Discount (10%): {discount:.2f}")
else:
    print("Discount: 0")

total = subtotal - discount
print(f"Total Amount: {total:.2f}")

payment = float(input("\nEnter payment amount: "))

if payment < total:
    print("Insufficient payment!")
else:
    change = payment - total
    print(f"Change: {change:.2f}")