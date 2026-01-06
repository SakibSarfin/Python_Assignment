# Assignment 1: Student Grade Management

students = {

    "Alice": {"Math": 85, "Science": 90},

    "Bob": {"Math": 78, "Science": 82},

    "Charlie": {"Math": 92, "Science": 88}

}

# Print all student names with their marks
print("Student Names with Marks:")
for name, marks in students.items():
    print(name, "->", marks)

# Add a new student "David"
students["David"] = {"Math": 80, "Science": 85}
print("\nAfter Adding David:")
print(students)

# Update Bob’s Science mark to 90
students["Bob"]["Science"] = 90
print("\nAfter Updating Bob’s Science Mark:")
print(students)

# Delete Charlie from the dictionary
del students["Charlie"]
print("\nAfter Deleting Charlie:")
print(students)

# Print the highest Math score among all students
highest_math = 0

for marks in students.values():
    if marks["Math"] > highest_math:
        highest_math = marks["Math"]

print("\nHighest Math Score:", highest_math)
