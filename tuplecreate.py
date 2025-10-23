# 1. Items and their prices are stored in a main tuple.
# Each item is a (name, price) tuple.
inventory = (
    ("Laptop", 1200.00),
    ("Mouse", 25.50),
    ("Keyboard", 75.00),
    ("Monitor", 350.99),
    ("Webcam", 45.00)
)

def view_inventory(inv):
    """2. Views all items and prices by iterating over the tuple."""
    if not inv:
        print("\n*** Inventory is currently empty. ***")
        return

    print("\n--- Current Inventory ---")
    # Iterating over the tuple of tuples
    for item, price in inv:
        # Accessing the tuple elements: item[0] is name, item[1] is price
        print(f"Item: {item:<10} | Price: ${price:>.2f}")
    print("-------------------------")

# --------------------------------------------------

def search_item(inv):
    """3. Searches for a specific item and displays its price."""
    search_term = input("Enter the name of the item to search for: ").strip()
    
    found = False
    # Iterating and accessing elements
    for item_name, item_price in inv:
        if item_name.lower() == search_term.lower():
            print(f"\nItem Found: {item_name} -> Price: ${item_price:>.2f}")
            # Tuple Method: count() (Optional demonstration)
            print(f"(Note: The name '{item_name}' appears {inv.count((item_name, item_price))} time(s).)")
            found = True
            break
            
    if not found:
        print(f"Item '{search_term}' not found in inventory.")

# --------------------------------------------------

def remove_item(inv):
    """
    4. "Removes" an item by creating a new tuple, 
       demonstrating slicing and concatenation.
    """
    global inventory # Use global keyword to reassign the main inventory tuple
    
    view_inventory(inv)
    if not inv:
        return
        
    remove_term = input("Enter the name of the item to remove: ").strip()
    
    index_to_remove = -1
    
    # Find the index of the item to remove
    for i, (item_name, price) in enumerate(inv):
        if item_name.lower() == remove_term.lower():
            index_to_remove = i
            break
            
    if index_to_remove != -1:
        # --- Tuple Slicing and Concatenation (The Key Operation) ---
        
        # Slice 1: All elements *before* the item
        before = inv[:index_to_remove]
        
        # Slice 2: All elements *after* the item
        after = inv[index_to_remove + 1:]
        
        # Concatenation: Create a *new* tuple by joining the two slices
        # This new tuple excludes the item at index_to_remove
        new_inventory = before + after
        
        # Reassign the global variable to the new tuple
        inventory = new_inventory
        
        print(f"\nItem '{remove_term}' removed successfully (New tuple assigned).")
        print(f"New inventory size: {len(inventory)}")
    else:
        print(f"Item '{remove_term}' not found. No change made.")
        
    return inventory # Return the new tuple

# --------------------------------------------------

def main_menu():
    """Displays the main menu and handles user input."""
    while True:
        print("\n*** Tuple Inventory Manager ***")
        print("1. View Inventory")
        print("2. Search for Item")
        print("3. Remove Item (Create New Tuple)")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            view_inventory(inventory)
        elif choice == '2':
            search_item(inventory)
        elif choice == '3':
            remove_item(inventory)
        elif choice == '4':
            print("Exiting program. Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

# Run the main program
if __name__ == "__main__":
    main_menu()