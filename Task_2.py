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

print("===== CANTEEN RECEIPT =====")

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
        break
