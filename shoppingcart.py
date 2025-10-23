# The main data structure: a list of nested lists.
# Each nested list represents an item: [product_name (string), price (float)]
shopping_cart = [
    ["Laptop Bag", 45.99],
    ["Water Bottle", 15.50],
    ["Notebook", 5.00]
]

def view_cart():
    """Displays all items in the cart and the total items/price."""
    if not shopping_cart:
        print("\n🛒 Your shopping cart is empty.")
        return

    total_items = len(shopping_cart)
    total_price = 0.0

    print("\n--- Your Shopping Cart ---")
    print(f"Total Items: {total_items}")
    
    # Iterate over the list of nested lists
    for index, item in enumerate(shopping_cart):
        product_name = item[0]  # Accessing product name (index 0)
        price = item[1]         # Accessing price (index 1)
        
        print(f"{index + 1}. {product_name:<15} - ${price:>.2f}")
        total_price += price
        
    print("--------------------------")
    # Display the total price (required output)
    print(f"💰 Total Price: ${total_price:>.2f}")
    print("--------------------------")

# --------------------------------------------------

def add_product():
    """Allows users to add a new product and price to the cart."""
    name = input("Enter product name to add: ").strip()
    
    if not name:
        print("❌ Product name cannot be empty.")
        return

    while True:
        try:
            price = float(input(f"Enter price for '{name}': $"))
            if price >= 0:
                break
            else:
                print("Price must be non-negative.")
        except ValueError:
            print("❌ Invalid input. Please enter a valid number for the price.")

    # Adding a new nested list [name, price] to the main list
    shopping_cart.append([name, price])
    print(f"✅ '{name}' (${price:.2f}) added to the cart.")

# --------------------------------------------------

def remove_product():
    """Allows users to remove a product by name."""
    view_cart()
    if not shopping_cart:
        return

    name_to_remove = input("Enter the name of the product to remove: ").strip()
    
    # Find the index of the item to remove
    index_to_remove = -1
    
    # Iterate to find the matching product name
    for i, item in enumerate(shopping_cart):
        if item[0].lower() == name_to_remove.lower():
            index_to_remove = i
            break
            
    if index_to_remove != -1:
        # Use the list method .pop() to remove the element by index
        removed_item = shopping_cart.pop(index_to_remove)
        print(f"✅ Product '{removed_item[0]}' (${removed_item[1]:.2f}) removed from the cart.")
    else:
        print(f"❌ Error: Product '{name_to_remove}' not found in the cart.")

# --------------------------------------------------

def main_menu():
    """Main function to run the shopping cart system."""
    while True:
        print("\n*** Simple Shopping Cart System ***")
        print("1. Add Product")
        print("2. Remove Product by Name")
        print("3. View Cart & Totals")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            add_product()
        elif choice == '2':
            remove_product()
        elif choice == '3':
            view_cart()
        elif choice == '4':
            print("Thank you for shopping! Exiting program. 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

# Run the main program
if __name__ == "__main__":
    main_menu()