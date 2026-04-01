# -------------------------------
# Restaurant Order System - Task 1
# -------------------------------

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# -------------------------------
# Task 1 — Explore Menu
# -------------------------------

print("\n--- MENU ---")

categories = ["Starters", "Mains", "Desserts"]

for cat in categories:
    print(f"\n===== {cat} =====")
    
    for item in menu:
        details = menu[item]
        
        if details["category"] == cat:
            price = details["price"]
            
            if details["available"]:
                status = "[Available]"
            else:
                status = "[Unavailable]"
            
            print(f"{item:<15} ₹{price:.2f}   {status}")


# total items
total_items = len(menu)

# available items
available_count = 0
for item in menu:
    if menu[item]["available"]:
        available_count += 1

# most expensive item
max_price = 0
max_item = ""

for item in menu:
    if menu[item]["price"] > max_price:
        max_price = menu[item]["price"]
        max_item = item

# items under 150
cheap_items = []

for item in menu:
    if menu[item]["price"] < 150:
        cheap_items.append((item, menu[item]["price"]))


print("\nTotal items on menu:", total_items)
print("Available items:", available_count)

print("Most expensive item:", max_item, "-", max_price)

print("\nItems under ₹150:")
for name, price in cheap_items:
    print(name, "-", price)

    # -------------------------------
# Task 2 — Cart Operations
# -------------------------------

cart = []

# function to add item
def add_item(item_name, qty):
    
    # check if item exists
    if item_name not in menu:
        print(f"{item_name} not found in menu")
        return
    
    # check availability
    if not menu[item_name]["available"]:
        print(f"{item_name} is currently unavailable")
        return
    
    # check if already in cart
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += qty
            print(f"Updated {item_name} quantity to {entry['quantity']}")
            return
    
    # else add new entry
    cart.append({
        "item": item_name,
        "quantity": qty,
        "price": menu[item_name]["price"]
    })
    
    print(f"Added {item_name} x{qty}")


# function to remove item
def remove_item(item_name):
    
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f"Removed {item_name}")
            return
    
    print(f"{item_name} not in cart")


# function to update quantity
def update_quantity(item_name, qty):
    
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = qty
            print(f"{item_name} quantity updated to {qty}")
            return
    
    print(f"{item_name} not found in cart")


# helper to print cart
def print_cart():
    print("\nCurrent Cart:")
    if len(cart) == 0:
        print("Cart is empty")
        return
    
    for entry in cart:
        print(entry)


# -------------------------------
# Simulation steps
# -------------------------------

add_item("Paneer Tikka", 2)
print_cart()

add_item("Gulab Jamun", 1)
print_cart()

add_item("Paneer Tikka", 1)   # should update
print_cart()

add_item("Mystery Burger", 1)  # not in menu
print_cart()

add_item("Chicken Wings", 1)   # unavailable
print_cart()

remove_item("Gulab Jamun")
print_cart()


# -------------------------------
# Final Order Summary
# -------------------------------

print("\n========== Order Summary ==========")

subtotal = 0

for entry in cart:
    name = entry["item"]
    qty = entry["quantity"]
    price = entry["price"]
    
    total_price = qty * price
    subtotal += total_price
    
    print(f"{name:<18} x{qty}    ₹{total_price:.2f}")

print("------------------------------------")

gst = subtotal * 0.05
total = subtotal + gst

print(f"Subtotal:                ₹{subtotal:.2f}")
print(f"GST (5%):                ₹{gst:.2f}")
print(f"Total Payable:           ₹{total:.2f}")
print("====================================")

# -------------------------------
# Task 3 — Inventory Tracker
# -------------------------------

import copy

# deep copy backup
inventory_backup = copy.deepcopy(inventory)

# checking deep copy works
print("\n--- Checking Deep Copy ---")

# manually change one value
inventory["Paneer Tikka"]["stock"] = 5

print("Modified Inventory Stock:", inventory["Paneer Tikka"]["stock"])
print("Backup Inventory Stock:", inventory_backup["Paneer Tikka"]["stock"])

# restore original value
inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]

print("\nInventory restored.\n")


# -------------------------------
# Order fulfilment
# -------------------------------

print("--- Updating Inventory After Order ---")

for entry in cart:
    item = entry["item"]
    qty = entry["quantity"]
    
    available_stock = inventory[item]["stock"]
    
    if available_stock >= qty:
        inventory[item]["stock"] -= qty
    else:
        print(f"Not enough stock for {item}. Only {available_stock} available.")
        inventory[item]["stock"] = 0


# -------------------------------
# Reorder alerts
# -------------------------------

print("\n--- Reorder Alerts ---")

for item in inventory:
    stock = inventory[item]["stock"]
    reorder_level = inventory[item]["reorder_level"]
    
    if stock <= reorder_level:
        print(f"⚠ Reorder Alert: {item} — Only {stock} unit(s) left (reorder level: {reorder_level})")


# -------------------------------
# Final inventory check
# -------------------------------

print("\n--- Final Inventory ---")
for item in inventory:
    print(item, ":", inventory[item])

print("\n--- Backup Inventory ---")
for item in inventory_backup:
    print(item, ":", inventory_backup[item])

    # -------------------------------
# Task 4 — Daily Sales Log Analysis
# -------------------------------

print("\n--- Daily Revenue ---")

daily_revenue = {}

# revenue per day
for date in sales_log:
    total = 0
    
    for order in sales_log[date]:
        total += order["total"]
    
    daily_revenue[date] = total
    print(date, ":", total)


# best selling day
best_day = ""
max_revenue = 0

for date in daily_revenue:
    if daily_revenue[date] > max_revenue:
        max_revenue = daily_revenue[date]
        best_day = date

print("\nBest Selling Day:", best_day, "-", max_revenue)


# most ordered item
item_count = {}

for date in sales_log:
    for order in sales_log[date]:
        for item in order["items"]:
            if item not in item_count:
                item_count[item] = 1
            else:
                item_count[item] += 1

top_item = ""
top_count = 0

for item in item_count:
    if item_count[item] > top_count:
        top_count = item_count[item]
        top_item = item

print("\nMost Ordered Item:", top_item, "-", top_count)


# adding new day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]


# reprint revenue
print("\n--- Updated Daily Revenue ---")

daily_revenue = {}

for date in sales_log:
    total = 0
    
    for order in sales_log[date]:
        total += order["total"]
    
    daily_revenue[date] = total
    print(date, ":", total)


# updated best day
best_day = ""
max_revenue = 0

for date in daily_revenue:
    if daily_revenue[date] > max_revenue:
        max_revenue = daily_revenue[date]
        best_day = date

print("\nUpdated Best Selling Day:", best_day, "-", max_revenue)


# numbered list of all orders
print("\n--- All Orders ---")

count = 1

for date in sales_log:
    for order in sales_log[date]:
        items_str = ", ".join(order["items"])
        print(f"{count}. [{date}] Order #{order['order_id']} — ₹{order['total']:.2f} — Items: {items_str}")
        count += 1