
# Practical: Understanding the Assert Keyword in Python
# and Applying Assertions in Various Scenarios

# Task 3:
# Add an assertion to check that a dictionary
# contains a specific key-value pair before
# proceeding with its operations.

# Program:

student = {
    "name": "Vaishnavi",
    "age": 20,
    "branch": "IT"
}

assert student.get("branch") == "IT", "Required key-value pair not found"

print("Required key-value pair exists")

print("Student Name:", student["name"])
print("Student Age:", student["age"])
print("Student Branch:", student["branch"])

# Output:
# Required key-value pair exists
# Student Name: Vaishnavi
# Student Age: 20
# Student Branch: IT
