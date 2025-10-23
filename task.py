# ====================================================================
# A. TUPLE OPERATIONS (1-13)
# ====================================================================

print("=== TUPLE OPERATIONS ===")

# 1. Create a tuple with five different fruits and print it.
fruits_tuple = ("apple", "banana", "cherry", "date", "elderberry")
print(f"1. Created Tuple: {fruits_tuple}")

# 2. Tuple Operations - Indexing & Length:
# Access the third element (index 2)
third_fruit = fruits_tuple[2]
# Print its length using len()
tuple_length = len(fruits_tuple)
print(f"2. Third element: '{third_fruit}' | Tuple Length: {tuple_length}")

# 3. Accessing Tuple Elements:
# Create a tuple with 5 numbers
numbers_tuple = (10, 20, 30, 40, 50)
# Access the first (index 0) and last (index -1) elements
first_element = numbers_tuple[0]
last_element = numbers_tuple[-1]
print(f"3. First element: {first_element} | Last element: {last_element}")

# 4. Concatenation of Tuples:
tuple_numbers = (1, 2, 3)
tuple_names = ("Adam", "Beth", "Cain")
# Concatenate them using the + operator
combined_tuple = tuple_numbers + tuple_names
print(f"4. Concatenated Tuple: {combined_tuple}")

# 5. Tuple Slicing:
# Create a tuple of numbers from 1 to 10
ten_numbers = tuple(range(1, 11))
# Extract a slice containing elements from index 2 (inclusive) to 7 (exclusive)
sliced_tuple = ten_numbers[2:7]
print(f"5. Original Tuple (1-10): {ten_numbers}")
print(f"   Sliced Tuple [index 2 to 7]: {sliced_tuple}")

# 6. Modifying a Tuple (Indirectly):
mutable_tuple = ("Book", 2020, "Hardcover")
print(f"6. Original Tuple: {mutable_tuple}")

# Convert to a list
temp_list = list(mutable_tuple)
# Modify an element (e.g., change the year)
temp_list[1] = 2025
# Convert it back to a tuple
modified_tuple = tuple(temp_list)
print(f"   Modified Tuple (indirectly): {modified_tuple}")

# 7. Deleting a Tuple:
delete_me_tuple = ("a", "b", "c")
print(f"7. Tuple created for deletion: {delete_me_tuple}")
# Delete the entire tuple object
del delete_me_tuple

# Try to print it to observe the error (NameError will occur)
print("   Attempting to print the deleted tuple will cause a NameError (Commented out):")
# try:
#     print(delete_me_tuple)
# except NameError as e:
#     print(f"   Error observed: {e}")

# 8. Using Tuple Methods:
repeated_tuple = (1, 5, 2, 5, 5, 3, 5)
# Use .count() to find how many times '5' appears
count_of_five = repeated_tuple.count(5)
# Use .index() (another method) to find the first position of '2'
index_of_two = repeated_tuple.index(2)
print(f"8. Repeated Tuple: {repeated_tuple}")
print(f"   Count of '5': {count_of_five}")
print(f"   First index of '2': {index_of_two}")

# 9. Tuple Built-In Functions:
calc_tuple = (15, 8, 22, 4, 30)
# max(), min(), and sum()
max_val = max(calc_tuple)
min_val = min(calc_tuple)
sum_val = sum(calc_tuple)
print(f"9. Calculation Tuple: {calc_tuple}")
print(f"   Max: {max_val} | Min: {min_val} | Sum: {sum_val}")

# 10. Tuple vs List - Mutability Test:
mutable_test_tuple = (100, 200, 300)
mutable_test_list = [100, 200, 300]

print(f"10. Mutability Test - Original List: {mutable_test_list}")
mutable_test_list[1] = 999  # Success for List
print(f"    List after modification: {mutable_test_list}")

print(f"    Original Tuple: {mutable_test_tuple}")
print("    Attempting to modify tuple[1] = 999 will cause a TypeError (Commented out):")
# try:
#     mutable_test_tuple[1] = 999
# except TypeError as e:
#     print(f"    Error observed: {e}")
print("    Result: Lists are mutable (changeable); Tuples are immutable (unchangeable).")

# 11. Check if an Element Exists in a Tuple:
check_tuple = (10, 20, 30, 40)
check_number = 30

# Use the 'in' operator
if check_number in check_tuple:
    print(f"11. The number {check_number} exists in {check_tuple}.")
else:
    print(f"11. The number {check_number} does not exist in {check_tuple}.")

# 12. Unpacking a Tuple:
colors_tuple = ("Red", "Green", "Blue", "Yellow")
# Unpack into four different variables
c1, c2, c3, c4 = colors_tuple
print(f"12. Unpacked Colors: {c1}, {c2}, {c3}, {c4}")

# 13. Iterate Over a Tuple:
names_tuple = ("john", "jane", "alex")
print("13. Iterating and converting to uppercase:")
for name in names_tuple:
    print(f"   {name.upper()}")

# ====================================================================
# B. LIST OPERATIONS (14-25)
# ====================================================================

print("\n=== LIST OPERATIONS ===")

# 14. Create a list of 5 favorite movies and print it.
movies_list = ["The Matrix", "Inception", "Arrival", "Pulp Fiction", "Parasite"]
print(f"14. Favorite Movies List: {movies_list}")

# 15. Access the 2nd and 4th elements from a given list and print them.
second_movie = movies_list[1]  # 2nd element is at index 1
fourth_movie = movies_list[3]  # 4th element is at index 3
print(f"15. 2nd element: '{second_movie}' | 4th element: '{fourth_movie}'")

# 16. Add three new items to an existing list of fruits using .append() and .insert().
current_fruits = ["kiwi", "grape"]
# .append() adds to the end
current_fruits.append("mango")
# .insert() adds at a specific index (e.g., at the beginning, index 0)
current_fruits.insert(0, "orange")
# Add another one with append
current_fruits.append("pineapple")
print(f"16. Fruits List after .append() and .insert(): {current_fruits}")

# 17. Update the value of an element in a list.
book_list = ["The Hobbit", "1984", "Moby Dick"]
print(f"17. Original Book List: {book_list}")
# Change "1984" (at index 1) to "Animal Farm"
book_list[1] = "Animal Farm"
print(f"    Updated Book List: {book_list}")

# 18. Remove a specific item from a list using .remove() and del.
remove_list = ["a", "b", "c", "d", "e"]
print(f"18. Original Remove List: {remove_list}")
# .remove() removes the *first occurrence* of a specified value
remove_list.remove("b")
# del removes the item at a specified index (e.g., remove 'd', which is now at index 2)
del remove_list[2] # original 'd' is now at index 2 ('c' is at 1, 'd' is at 2, 'e' is at 3)
print(f"    List after .remove('b') and del index 2 ('d'): {remove_list}")

# 19. Iterate through a list of numbers and print only the even numbers.
number_list = [1, 2, 5, 8, 11, 14, 17, 20]
print("19. Even numbers in [1, 2, 5, 8, 11, 14, 17, 20]:")
for num in number_list:
    if num % 2 == 0:
        print(f"   {num}")

# 20. Iterate through a list of names and print them in uppercase.
names_list = ["sam", "tina", "leo"]
print("20. Names in uppercase:")
for name in names_list:
    print(f"   {name.upper()}")

# 21. Reverse a given list using slicing ([::-1]) and print the reversed list.
original_list = [10, 20, 30, 40, 50]
# Slicing with a step of -1 creates a new reversed list
reversed_list = original_list[::-1]
print(f"21. Original List: {original_list}")
print(f"    Reversed List (using [::-1]): {reversed_list}")

# 22. Create a nested list representing students and their marks, then print the marks of a specific student.
student_marks = [
    ["John", 85],
    ["Sue", 92],
    ["Mike", 78]
]
# Print marks of "Sue" (at index 1, marks are at index 1 of the inner list)
sue_marks = student_marks[1][1]
print(f"22a. Sue's marks: {sue_marks}")

# Flatten a nested list
nested_list = [[1, 2], [3, 4], [5, 6]]
flattened_list = []
for sublist in nested_list:
    # Use .extend() to add all elements of the sublist to the flattened list
    flattened_list.extend(sublist)
print(f"22b. Flattened List: {flattened_list}")

# 23. Sort a list of numbers in ascending and descending order using .sort().
sort_list = [8, 3, 5, 1, 9, 2]
print(f"23. Original Sort List: {sort_list}")
# Ascending (in-place modification)
sort_list.sort()
print(f"    Ascending Sort: {sort_list}")
# Descending (in-place modification)
sort_list.sort(reverse=True)
print(f"    Descending Sort: {sort_list}")

# 24. Find the maximum and minimum values in a list of numbers.
calc_list = [45, 12, 88, 34, 6]
# max() and min() built-in functions
max_in_list = max(calc_list)
min_in_list = min(calc_list)
print(f"24. List: {calc_list}")
print(f"    Maximum Value: {max_in_list} | Minimum Value: {min_in_list}")

# 25. Write a program to remove duplicates from a given list without using set().
duplicate_list = [1, 2, 2, 3, 4, 3, 5, 1]
unique_list = []
for item in duplicate_list:
    # Check if the item is NOT already in the unique list
    if item not in unique_list:
        unique_list.append(item)

print(f"25. List with Duplicates: {duplicate_list}")
print(f"    List with Duplicates Removed (without set()): {unique_list}")