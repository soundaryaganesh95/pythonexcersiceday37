# The main data structure: a list where each element is a dictionary
# Example: [{'task': 'Buy groceries', 'completed': False}, ...]
todo_list = []

def display_tasks():
    """Displays all pending tasks in the list."""
    if not todo_list:
        print("\n🎉 Your to-do list is empty! Add a new task.")
        return

    print("\n--- PENDING TO-DO LIST ---")
    
    # Iterating over the list to display tasks
    has_pending = False
    for index, task_item in enumerate(todo_list):
        task_status = "✅" if task_item['completed'] else "⏳"
        
        # Check if the task is pending (not completed)
        if not task_item['completed']:
            print(f"{index + 1}. {task_status} {task_item['task']}")
            has_pending = True
            
    if not has_pending:
        print("✅ Great job! All tasks are completed!")
        
    print("--------------------------\n")

# --------------------------------------------------

def add_task():
    """Adds a new task to the list."""
    task_name = input("Enter the new task to add: ").strip()
    
    if task_name:
        # Creating a new dictionary element and using .append() to add it to the list
        new_task = {'task': task_name, 'completed': False}
        todo_list.append(new_task)
        print(f"Task '{task_name}' added to the list.")
    else:
        print("Task name cannot be empty.")

# --------------------------------------------------

def mark_completed():
    """Marks an existing task as completed."""
    display_tasks() # Show the list so the user knows which number to pick
    
    if not todo_list:
        return

    try:
        # Get the task number (index + 1) from the user
        task_num = int(input("Enter the number of the task to mark as COMPLETED: "))
        
        # Calculate the actual list index (task_num - 1)
        index = task_num - 1
        
        # Input validation for list index
        if 0 <= index < len(todo_list):
            # Updating the element: Modify the 'completed' value in the dictionary at the specified index
            if not todo_list[index]['completed']:
                todo_list[index]['completed'] = True
                print(f"Task '{todo_list[index]['task']}' marked as completed! 🎉")
            else:
                print(f"Task '{todo_list[index]['task']}' was already completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# --------------------------------------------------

def remove_task():
    """Removes a task from the list."""
    display_tasks() # Show the list so the user knows which number to pick

    if not todo_list:
        return

    try:
        task_num = int(input("Enter the number of the task to REMOVE: "))
        index = task_num - 1
        
        # Input validation for list index
        if 0 <= index < len(todo_list):
            # Using the list method .pop() to remove the element by index
            removed_task = todo_list.pop(index)
            print(f"Task '{removed_task['task']}' was removed from the list.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# --------------------------------------------------

def main_menu():
    """Displays the main menu and handles user input."""
    while True:
        print("\n*** Simple To-Do List Manager ***")
        print("1. Add New Task")
        print("2. Mark Task as Completed")
        print("3. Remove Task")
        print("4. View Pending Tasks")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_task()
        elif choice == '2':
            mark_completed()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            display_tasks()
        elif choice == '5':
            print("Goodbye! Don't forget your tasks! 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# Run the main program
if __name__ == "__main__":
    main_menu()