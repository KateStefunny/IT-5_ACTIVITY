
#Combine the corrected program from Task 1 and the developed program from 
# Task 2 into a complete Canteen Ordering and Billing Management System.

menu = {
    "Burger": 85,
    "Fries": 45,
    "Drink": 30,
    "Chicken": 120
}

orders = {}

print("===== CANTEEN MENU =====")

for item, price in menu.items():
    print(f"{item} - {price}")

number = int(input("\nEnter number of order attempts: "))

for i in range(1, number + 1):
    print(f"\nOrder {i}")

    item = input("Enter item name: ").strip().title()

    if item not in menu:
        print("Item not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
        continue

    orders[item] = orders.get(item, 0) + quantity

if not orders:
    print("\nNo valid orders were placed.")
else:
    subtotal = 0
    print("\n===== RECEIPT =====")
    for item, quantity in orders.items():
        item_total = menu[item] * quantity
        subtotal += item_total
        print(f"{item} x {quantity} = {item_total:.2f}")

    print(f"Subtotal: {subtotal:.2f}")

    discount = 0
    if subtotal >= 500:
        discount = subtotal * 0.10

    final_total = subtotal - discount
    print(f"Discount: {discount:.2f}")
    print(f"Total Amount Due: {final_total:.2f}")

    while True:
        cash = float(input("Enter cash tendered: "))
        if cash < final_total:
            print("Insufficient cash!")
        else:
            change = cash - final_total
            print(f"Change: {change:.2f}")
            break
