'''
Inventory.py
Keeps track of an arbitrary inventory and its values while allowing the
 user to record sold products.
'''
inventory = {
 "laptop": {"price": 1200, "quantity": 4},
 "mouse": {"price": 25, "quantity": 20},
 "keyboard": {"price": 75, "quantity": 10}
}

def get_valid_items():
    valid_items = list(inventory.keys())
    for item in valid_items:
        if inventory[item]["quantity"] == 0:
            valid_items.remove(item)
    return valid_items

def display_values():
    total_value = 0
    values = {}
    for item in inventory:
        product_value = inventory[item]["price"] * inventory[item]["quantity"]
        total_value += product_value
        values[item] = product_value

    print("  Product Values:" ,values)
    print("  Total Value:", total_value)

    values_sorted = sorted(values.items(), key=lambda x:x[1], reverse=True)
    print(f"  Most valuable Product: {values_sorted[0]}")

print("Welcome to Inventory tracker!")
print("When you sell a product, enter it's name in this system.")
print("Enter 'exit' when you would like to end your session.")
print(f"Products Available: {get_valid_items()}")

print("---------------------")
print("Starting values:")
display_values()

item = None
while item != "exit":
    print("----------------------")
    item = input("Enter the product sold: ").lower()
    if item in inventory:
        if inventory[item]["quantity"] != 0:
            inventory[item]["quantity"] -= 1
            print(f"A {item} was sold and inventory was updated successfully!")
            print("Current values:")
            display_values()
        else:
            print("Product sold out.")
            print(f"Please enter a valid item or type 'exit'. Valid items: {get_valid_items()}")
    elif item == "exit":
        print("Exiting inventory. Thanks for doing business with us!")
    else:
        print("Product not in inventory.")
        print(f"Please enter a valid item or type 'exit'. Valid items: {get_valid_items()}")
