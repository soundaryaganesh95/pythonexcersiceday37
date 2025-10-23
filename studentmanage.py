# The main data structure: a list to store student names.
student_names = ["Alice Johnson", "Bob Smith", "Charlie Brown"]

def display_students():
    """Displays all student names using a loop."""
    if not student_names:
        print("\n*** The student list is currently empty. ***")
        return

    print("\n--- Current Student List ---")
    # Displaying all student names using enumeration for numbered output
    for index, name in enumerate(student_names):
        print(f"{index + 1}. {name}")
    print("----------------------------")

# --------------------------------------------------

def add_student():
    """Allows users to add a new student."""
    name = input("Enter the name of the new student: ").strip()
    if name:
        # Adding to the list using .append()
        student_names.append(name)
        print(f"✅ Student '{name}' added successfully.")
    else:
        print("❌ Student name cannot be empty.")

# --------------------------------------------------

def remove_student():
    """Allows users to remove a student by name."""
    display_students()
    if not student_names:
        return

    name_to_remove = input("Enter the full name of the student to remove: ").strip()

    try:
        # Removing the student by value using .remove()
        student_names.remove(name_to_remove)
        print(f"✅ Student '{name_to_remove}' removed successfully.")
    except ValueError:
        # Handles the case where the name is not found in the list
        print(f"❌ Error: Student '{name_to_remove}' not found in the list.")

# --------------------------------------------------

def update_student_name():
    """Allows users to update a student’s name by finding their current name."""
    display_students()
    if not student_names:
        return

    old_name = input("Enter the current full name of the student to update: ").strip()
    new_name = input(f"Enter the new name for '{old_name}': ").strip()

    if not new_name:
        print("❌ New name cannot be empty.")
        return

    # Find the index of the student to update
    try:
        # Getting the index of the element
        index_to_update = student_names.index(old_name)

        # Updating the list element using index assignment
        student_names[index_to_update] = new_name
        print(f"✅ Student name updated from '{old_name}' to '{new_name}'.")

    except ValueError:
        # Handles the case where the name is not found in the list
        print(f"❌ Error: Student '{old_name}' not found in the list.")

# --------------------------------------------------

def main_menu():
    """Main function to run the student management system."""
    while True: # Ensure the system runs until the user decides to exit
        print("\n*** Student Management System ***")
        print("1. Add New Student")
        print("2. Remove Student")
        print("3. Update Student Name")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            remove_student()
        elif choice == '3':
            update_student_name()
        elif choice == '4':
            display_students()
        elif choice == '5':
            print("Exiting system. Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# Run the main program
if __name__ == "__main__":
    main_menu()