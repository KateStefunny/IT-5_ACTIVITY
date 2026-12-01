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

print("\n===== ORDER SUMMARY =====")

grand_total = 0

for item, quantity in orders.items():
    subtotal = menu[item] * quantity
    grand_total += subtotal
    print(f"{item} x {quantity} = {subtotal}")

 print(f"{item} x {quantity} = {subtotal}")
