
# Task 4:
# Verify that all dictionaries in a list
# have the same key names.

students = [
    {"name": "Amit", "age": 20},
    {"name": "Rahul", "age": 21},
    {"name": "Priya", "age": 22}
]

keys = students[0].keys()

assert all(student.keys() == keys for student in students), "Keys are not same"

print("All dictionaries have same keys")

# Output:
# All dictionaries have same keys
