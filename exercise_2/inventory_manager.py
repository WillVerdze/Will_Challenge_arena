def format_currency(amount):
    # Format number with commas and 2 decimals, e.g. $2,847.50
    return f"${amount:,.2f}"

def add_new_item(inventory):
    name = input("Enter item name: ").strip().title()
    if name in inventory:
        print(f"Item '{name}' already exists.")
        return
    try:
        price = float(input("Enter price: "))
        stock = int(input("Enter stock quantity: "))
        category = input("Enter category: ").strip().title()
    except ValueError:
        print("Invalid input! Price must be a number and stock must be an integer.")
        return
    inventory[name] = {"price": price, "stock": stock, "category": category}
    print(f"Item '{name}' added successfully.")

def update_stock(inventory):
    name = input("Enter item name to update: ").strip().title()
    if name not in inventory:
        print(f"Item '{name}' not found.")
        return
    try:
        change = int(input("Enter stock change (positive to add, negative to remove): "))
    except ValueError:
        print("Invalid input! Please enter an integer.")
        return
    new_stock = inventory[name]["stock"] + change
    if new_stock < 0:
        print("Stock cannot go below zero.")
        return
    inventory[name]["stock"] = new_stock
    print(f"Stock for '{name}' updated to {new_stock}.")

def search_by_category(inventory):
    category = input("Category to search: ").strip().title()
    found_items = [ (name, data) for name, data in inventory.items() if data["category"] == category]
    if not found_items:
        print(f"No items found in {category}.")
        return
    print(f"Found {len(found_items)} item{'s' if len(found_items) != 1 else ''} in {category}:")
    for name, data in found_items:
        print(f"• {name} - {format_currency(data['price'])} ({data['stock']} in stock)")

def check_low_stock(inventory):
    low_stock_items = [(name, data) for name, data in inventory.items() if data["stock"] <= 5]
    if not low_stock_items:
        print("No low stock items.")
        return
    print("\n⚠️ LOW STOCK ALERT:")
    for name, data in low_stock_items:
        print(f"- {name} ({data['stock']} units remaining)")

def total_inventory_value(inventory):
    total = sum(data["price"] * data["stock"] for data in inventory.values())
    return total

def main():
    inventory = {
        "Laptop": {"price": 999.99, "stock": 2, "category": "Electronics"},
        "Mouse": {"price": 19.99, "stock": 3, "category": "Electronics"},
        "Phone": {"price": 599.99, "stock": 15, "category": "Electronics"},
        "Desk": {"price": 120.50, "stock": 10, "category": "Furniture"},
    }

    while True:
        total_value = total_inventory_value(inventory)
        print("\n=== SMART INVENTORY MANAGER ===")
        print(f"Current Inventory Value: {format_currency(total_value)}")

        check_low_stock(inventory)
        print("\nOptions:")
        print("1. Add new item")
        print("2. Update stock")
        print("3. Search items by category")
        print("4. Check low stock items")
        print("5. Calculate total inventory value")
        print("6. Exit")

        choice = input("\nChoose option: ").strip()

        if choice == "1":
            add_new_item(inventory)
        elif choice == "2":
            update_stock(inventory)
        elif choice == "3":
            search_by_category(inventory)
        elif choice == "4":
            check_low_stock(inventory)
        elif choice == "5":
            print(f"\nTotal inventory value: {format_currency(total_inventory_value(inventory))}")
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
