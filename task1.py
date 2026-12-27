# Understanding the Assert Keyword in Python
# Task 1:
# Modify the check_positive_number() function
# to assert that the number is neither None nor 0
# before performing any other checks.

def check_positive_number(num):
    assert num is not None, "Number cannot be None"
    assert num != 0, "Number cannot be zero"

    if num > 0:
        print("Positive number")
    else:
        print("Negative number")

check_positive_number(10)

# Output:
# Positive number
