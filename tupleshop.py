# Main data structure: A tuple of product names
shopping_cart_tuple = ("Milk", "Bread", "Eggs", "Milk", "Cheese", "Apples")
print(f"Initial Shopping Cart: {shopping_cart_tuple}\n")

# ====================================================================

def view_cart(cart):
    """Displays all products in the cart using tuple iteration."""
    if not cart:
        print("🛒 The cart is empty.")
        return

    print("--- Current Cart Contents ---")
    # Tuple Iteration
    for index, product in enumerate(cart):
        print(f"{index + 1}. {product}")
    print("-----------------------------\n")

# --------------------------------------------------------------------

def add_product(cart):
    """Adds a new product by converting to list, appending, and converting back to tuple."""
    global shopping_cart_tuple # Allows modification of the global tuple variable
    
    new_product = input("Enter the product name to add: ").strip()
    if not new_product:
        print("Product name cannot be empty.")
        return

    # Convert tuple to list (Mutability)
    temp_list = list(cart)
    
    # Add the item (List Operation)
    temp_list.append(new_product)
    
    # Convert list back to tuple (Immutability enforced)
    shopping_cart_tuple = tuple(temp_list)
    
    print(f"✅ '{new_product}' added. New cart size: {len(shopping_cart_tuple)}")

# --------------------------------------------------------------------

def remove_product(cart):
    """Removes a product by converting to list, removing, and converting back to tuple."""
    global shopping_cart_tuple # Allows modification of the global tuple variable
    
    view_cart(cart)
    if not cart:
        return

    product_to_remove = input("Enter the product name to remove: ").strip()

    # Convert tuple to list
    temp_list = list(cart)
    
    # Remove the item (List Operation)
    try:
        temp_list.remove(product_to_remove)
        
        # Convert list back to tuple
        shopping_cart_tuple = tuple(temp_list)
        
        print(f"✅ '{product_to_remove}' removed. New cart size: {len(shopping_cart_tuple)}")
        
    except ValueError:
        print(f"❌ Error: Product '{product_to_remove}' not found in the cart.")

# --------------------------------------------------------------------

def count_product(cart):
    """Finds how many times a specific product appears using .count()."""
    product = input("Enter the product name to count: ").strip()
    
    # Tuple Method: .count()
    count = cart.count(product)
    
    print(f"🔎 The product '{product}' appears {count} time(s) in the cart.")

# --------------------------------------------------------------------

def slice_cart(cart):
    """Displays only the first three items using tuple slicing."""
    if len(cart) < 3:
        print(f"Cart has only {len(cart)} items. Displaying all.")
        sliced_items = cart[:] # Display all
    else:
        # Tuple Slicing: [start:end] -> 0 (start) to 3 (exclusive)
        sliced_items = cart[:3]
        
    print(f"\n--- First Three Items (Tuple Slicing) ---")
    print(sliced_items)
    print("------------------------------------------")

# ====================================================================

def main_menu():
    """Displays the main menu and handles user input."""
    while True:
        print("\n*** Tuple Shopping Cart Manager ***")
        print("1. View All Products")
        print("2. Add New Product")
        print("3. Remove Product")
        print("4. Count Product Occurrences")
        print("5. View First Three Items (Slicing)")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            view_cart(shopping_cart_tuple)
        elif choice == '2':
            add_product(shopping_cart_tuple)
        elif choice == '3':
            remove_product(shopping_cart_tuple)
        elif choice == '4':
            count_product(shopping_cart_tuple)
        elif choice == '5':
            slice_cart(shopping_cart_tuple)
        elif choice == '6':
            print("Exiting program. Happy shopping! 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

# Run the main program
if __name__ == "__main__":
    main_menu()