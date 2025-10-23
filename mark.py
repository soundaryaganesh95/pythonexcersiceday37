# 1. Create a tuple containing marks of 5 subjects for a student.
# Tuple structure: (Mark1, Mark2, Mark3, Mark4, Mark5)
student_marks_tuple = (85, 92, 78, 95, 88)
print(f"Original Marks Tuple: {student_marks_tuple}")

print("\n--- Tuple Functions (Analysis) ---")

# 2. Calculate and print the total marks, highest marks, lowest marks, and average marks.

# Calculate Total Marks using sum()
total_marks = sum(student_marks_tuple)
print(f"Total Marks (sum()): {total_marks}")

# Find Highest Marks using max()
highest_mark = max(student_marks_tuple)
print(f"Highest Mark (max()): {highest_mark}")

# Find Lowest Marks using min()
lowest_mark = min(student_marks_tuple)
print(f"Lowest Mark (min()): {lowest_mark}")

# Calculate Average Marks
number_of_subjects = len(student_marks_tuple)
average_mark = total_marks / number_of_subjects
print(f"Number of Subjects (len()): {number_of_subjects}")
print(f"Average Mark: {average_mark:.2f}")

# ----------------------------------------------------
print("\n--- Tuple vs List (Mutability Test) ---")

# 3. Convert the tuple to a list, modify one of the subject marks, and convert it back to a tuple.

# Convert the tuple to a list
marks_list = list(student_marks_tuple)
print(f"Converted to List (Mutable): {marks_list}")

# Modify one of the subject marks (e.g., changing the third mark from 78 to 82)
# Lists are mutable, so we can change the element directly.
marks_list[2] = 82
print(f"List after modification: {marks_list}")

# Convert the list back to a tuple
updated_marks_tuple = tuple(marks_list)
print(f"Converted back to Tuple (Immutable): {updated_marks_tuple}")