
#The canteen needs a billing system that calculates 
#the total cost of purchased items, applies discounts, 
#and determines the customer's change. Use the given dictionary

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

subtotal = 0
print(" === RECEIPT === ")
for item, quantity in orders.items():
    price = menu.get(item)
    if price is None:
        print(f"Skipping unknown item: {item}")
        continue
    if quantity <= 0:
        continue

    item_total = price * quantity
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
