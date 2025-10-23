# The main data structure: a list where each element is a list
# containing [student_name (string), grade (integer/float)]
student_data = []

def add_student():
    """Adds a new student name and grade to the list."""
    name = input("Enter student name: ").strip()
    # Basic input validation for name
    if not name:
        print("Student name cannot be empty.")
        return

    while True:
        try:
            grade = float(input(f"Enter grade for {name}: "))
            # Basic grade validation (optional, can be adjusted)
            if 0 <= grade <= 100:
                break
            else:
                print("Grade must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number for the grade.")

    # Check if student already exists (optional, to avoid duplicates)
    for student in student_data:
        if student[0].lower() == name.lower():
            print(f"Student '{name}' already exists. Use the update option.")
            return

    # Adding the new student data as a list [name, grade] to the main list
    student_data.append([name, grade])
    print(f"Student '{name}' with grade {grade} added successfully.")

# --------------------------------------------------

def update_grade():
    """Updates the grade for an existing student."""
    name_to_update = input("Enter the name of the student to update the grade for: ").strip()
    
    # Iterate over the list to find the student
    found = False
    # student is a sub-list: [name, grade]
    for student in student_data:
        if student[0].lower() == name_to_update.lower():
            found = True
            while True:
                try:
                    new_grade = float(input(f"Enter the new grade for {student[0]}: "))
                    if 0 <= new_grade <= 100:
                        # Updating the grade (index 1 of the sub-list)
                        student[1] = new_grade
                        print(f"Grade for {student[0]} updated to {new_grade}.")
                        break
                    else:
                        print("Grade must be between 0 and 100.")
                except ValueError:
                    print("Invalid input. Please enter a number for the grade.")
            break # Exit loop once the student is found and updated

    if not found:
        print(f"Student '{name_to_update}' not found in the list.")

# --------------------------------------------------

def remove_student():
    """Removes a student and their grade from the list."""
    name_to_remove = input("Enter the name of the student to remove: ").strip()

    # Create a new list to store students who are NOT removed
    # or find the index and use .pop() or .remove()

    # Using .remove() is simpler here if we find the exact element
    index_to_remove = -1
    for i, student in enumerate(student_data):
        if student[0].lower() == name_to_remove.lower():
            index_to_remove = i
            break
            
    if index_to_remove != -1:
        # Use the list method .pop() to remove the element by index
        removed_student = student_data.pop(index_to_remove)
        print(f"Student '{removed_student[0]}' and grade {removed_student[1]} removed successfully.")
    else:
        print(f"Student '{name_to_remove}' not found in the list.")

# --------------------------------------------------

def display_students():
    """Displays all students and their grades."""
    if not student_data:
        print("\n*** The student list is currently empty. ***")
        return

    print("\n--- Student Grades ---")
    # Iterating over the list elements
    for student in student_data:
        name = student[0]
        grade = student[1]
        print(f"Name: {name:<20} | Grade: {grade:>.2f}")
    print("----------------------\n")

# --------------------------------------------------

def main_menu():
    """Displays the main menu and handles user input."""
    while True:
        print("\n*** Student Grade Tracker ***")
        print("1. Add New Student")
        print("2. Update Student's Grade")
        print("3. Remove Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            update_grade()
        elif choice == '3':
            remove_student()
        elif choice == '4':
            display_students()
        elif choice == '5':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# Run the main program
if __name__ == "__main__":
    main_menu()