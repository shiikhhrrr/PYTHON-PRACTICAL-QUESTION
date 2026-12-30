
import math
from datetime import datetime
from billing_utils import make_invoice

inventory = {
    "P101": {"name": "Notebook", "price": 80, "stock": 30, "category": "Stationery"},
    "P102": {"name": "Pen", "price": 50, "stock": 40, "category": "Stationery"},
    "P103": {"name": "USB", "price": 450, "stock": 15, "category": "Electronics"},
    "P104": {"name": "Bottle", "price": 220, "stock": 20, "category": "Lifestyle"}
}

promo_categories = {"Electronics", "Lifestyle"}
cart = []

while True:
    print("\nAvailable Products:")

    for code, item in inventory.items():
        print(code, item)

    code = input("Enter product code or done: ").upper()

    if code == "DONE":
        break

    if code not in inventory:
        print("Invalid product")
        continue

    try:
        qty = int(input("Enter quantity: "))

        if qty <= 0 or qty > inventory[code]["stock"]:
            print("Insufficient stock")
            continue

    except ValueError:
        print("Enter valid quantity")
        continue

    inventory[code]["stock"] -= qty
    cart.append((code, qty))

if cart:
    make_invoice(cart, inventory, promo_categories)
else:
    print("Cart is empty")
