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
    print("\nNo valid orders were placed. Exiting system.")
else:
    print("\n===== CANTEEN RECEIPT =====")
    subtotal = 0

    for item, quantity in orders.items():
        price = menu[item]
        item_total = price * quantity
        subtotal += item_total
        print(f"{item} x {quantity} (@ {price}) = {item_total}")

    print("---------------------------")
    print(f"Subtotal: {subtotal:.2f}")

    discount_rate = 0.10 if subtotal >= 500 else 0.0
    discount_amount = subtotal * discount_rate
    final_total = subtotal - discount_amount

    print(f"Discount ({int(discount_rate * 100)}%): -{discount_amount:.2f}")
    print(f"Total Amount Due: {final_total:.2f}")

    while True:
        cash = float(input("\nEnter cash tendered: "))

        if cash < final_total:
            print(f"Insufficient cash! You still need {final_total - cash:.2f}.")
        else:
            change = cash - final_total
            print(f"Change: {change:.2f}")
            print("Thank you for your purchase!")
            break
