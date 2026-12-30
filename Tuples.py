# Tuples 

# 1. Creation (parentheses are optional, but standard)
browsers = ("chrome", "firefox", "edge")
mixed = ("admin", 200, True)

# Single-item tuple REQUIRES a trailing comma
single = ("chrome",)  # Without the comma, this is just a string

# 2. Accessing Elements (Indexing & Slicing)
print(browsers[0])      # Output: chrome
print(browsers[-1])     # Output: edge
print(browsers[0:2])    # Output: ('chrome', 'firefox')

# 3. Unpacking
b1, b2, b3 = browsers   # Assigns each element to a separate variable

# 4. Built-in Methods (Only two exist due to immutability)
nums = (1, 2, 2, 3)
print(nums.count(2))    # Output: 2 (counts occurrences)
print(nums.index(3))    # Output: 3 (finds first index of value)


# 1. Create a tuple of fixed student details (Name, Age, Grade)
student = ("Ananya", 21, "A")

# 2. Access items by index
print("Student Name:", student[0])
print("Grade:", student[-1])

# 3. Unpack the tuple into separate variables
name, age, grade = student
print(f"{name} is {age} years old and scored grade {grade}.")

# 4. Loop through a tuple
subjects = ("Math", "Physics", "Computer Science")
print("\nEnrolled Subjects:")
for subject in subjects:
    print("-", subject)

# 5. Check if an item exists
if "Math" in subjects:
    print("\nMath is in the subject list.")

# 6. Demonstrate immutability (uncommenting the line below causes a TypeError)
# student[1] = 22  # TypeError: 'tuple' object does not support item assignment

