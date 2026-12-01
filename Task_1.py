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

for i in range(1, number + 1):#should be for i in range (1, number + 1)

    print("\nOrder", i)

    item = input("Enter item name: ").title()

    if item not  in  menu:#it should be (if item not in menu)if the user enters a valid item , it prints "Item not available!" and skips the order.
        print("Item not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:#(if quantity <= 0 )A user can order 0 of an item, and it will still be added to the order
        print("Invalid quantity!")
        continue

    orders[item] = quantity

print("\n===== ORDER SUMMARY =====")

for item, quantity in orders.items():
    print(item, "x", quantity)
