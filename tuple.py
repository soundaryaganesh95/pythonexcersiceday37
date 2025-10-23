# The main data structure: a list of tuples.
# Each tuple is (name, grade)
student_grades_data = [
    ("Alice", 92.5),
    ("Bob", 78.0),
    ("Charlie", 88.5),
    ("David", 95.0),
    ("Eve", 65.0)
]

def view_all_grades(data_tuple_list):
    """
    1. Views all student names and grades by iterating over the list of tuples.
    """
    print("\n--- All Student Grades ---")
    if not data_tuple_list:
        print("No student data available.")
        return

    # Iterating over the list of tuples
    for name, grade in data_tuple_list:
        # Accessing the tuple elements: name is at index 0, grade is at index 1
        print(f"Name: {name:<10} | Grade: {grade:>.2f}")
    print("--------------------------")

# --------------------------------------------------

def analyze_grades(data_tuple_list):
    """
    2. Calculates and displays the highest, lowest, and average grade 
       using built-in tuple functions.
    """
    if not data_tuple_list:
        print("No student data available for analysis.")
        return

    # First, extract only the grades into a new list
    # This uses a list comprehension for concise extraction (or you could use a loop)
    grades_only = [grade for name, grade in data_tuple_list]

    # --- Tuple Built-in Functions & List Operations ---
    
    # max(): Finds the highest value
    highest_grade = max(grades_only)
    
    # min(): Finds the lowest value
    lowest_grade = min(grades_only)
    
    # sum() and len(): Calculates the average
    average_grade = sum(grades_only) / len(grades_only)

    print("\n--- Grade Analysis ---")
    print(f"Total Students: {len(data_tuple_list)}")
    print(f"Highest Grade: {highest_grade:>.2f} (Using max())")
    print(f"Lowest Grade: {lowest_grade:>.2f} (Using min())")
    print(f"Average Grade: {average_grade:>.2f}")
    print("----------------------")

# --------------------------------------------------

def access_grade_by_index(data_tuple_list):
    """
    3. Accesses and displays a student's grade using their position (index) in the list.
    """
    if not data_tuple_list:
        print("No student data available.")
        return

    print("\n--- Access Grade by Index ---")
    
    # Display indexed list for user reference
    for i, (name, grade) in enumerate(data_tuple_list):
        print(f"[{i}]: {name}")
        
    try:
        # Get the index from the user
        index = int(input(f"Enter the index (0 to {len(data_tuple_list) - 1}) of the student to view their grade: "))
        
        # Accessing Tuples: Check if the index is valid
        if 0 <= index < len(data_tuple_list):
            
            # Access the student's tuple using list index
            student_tuple = data_tuple_list[index]
            
            # Access the grade using tuple index (index 1)
            name = student_tuple[0]
            grade = student_tuple[1]
            
            print(f"\nStudent at index {index} is {name}.")
            print(f"Their grade is: {grade:>.2f}")
        else:
            print("Invalid index entered.")
            
    except ValueError:
        print("Invalid input. Please enter an integer index.")
    except IndexError:
        # This is generally covered by the `if` check, but good practice to include
        print("Index out of range.")
        
# --------------------------------------------------

def main_menu():
    """Displays the main menu and handles user input."""
    while True:
        print("\n*** Student Tuple Grade Manager ***")
        print("1. View All Student Grades")
        print("2. Analyze Grades (Highest/Lowest/Average)")
        print("3. Access Grade by Index")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            view_all_grades(student_grades_data)
        elif choice == '2':
            analyze_grades(student_grades_data)
        elif choice == '3':
            access_grade_by_index(student_grades_data)
        elif choice == '4':
            print("Exiting program. Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

# Run the main program
if __name__ == "__main__":
    main_menu()