#Dictionary
# A Python dictionary is an unordered (insertion-ordered in Python 3.7+), 
# mutable collection that stores data as key: value pairs. 
# Keys must be unique and immutable (like strings, numbers, or tuples), 
# while values can be any data type.
# 1. Create a dictionary
student = {
    "name": "Ananya",
    "age": 21,
    "course": "Computer Science",
    "is_active": True
}

# 2. Access values safely
print("Name:", student["name"])
print("Grade:", student.get("grade", "Not Assigned"))  # Avoids KeyError if missing

# 3. Add and update key-value pairs
student["grade"] = "A"        # Adds a new key
student["age"] = 22           # Updates an existing key

# 4. Remove an item
removed_status = student.pop("is_active")

# 5. Loop through keys and values
print("\nStudent Profile:")
for key, value in student.items():
    print(f"{key}: {value}")

# 6. Check if a key exists
if "course" in student:
    print("\nEnrolled in:", student["course"])


config = {
    "browser": "chromium",
    "headless": True,
    "timeout": 5000,
    "retries": 2
}

# 1. Loop through KEYS only (Default behavior)
print("--- Keys ---")
for key in config:  # Same as: for key in config.keys():
    print(key)

# 2. Loop through VALUES only
print("\n--- Values ---")
for value in config.values():
    print(value)

# 3. Loop through BOTH keys and values (Most Common)
print("\n--- Key-Value Pairs ---")
for key, value in config.items():
    print(f"{key} -> {value}")

# 4. Loop with an index using enumerate()
print("\n--- Indexed Pairs ---")
for index, (key, value) in enumerate(config.items(), start=1):
    print(f"{index}. {key}: {value}")


    # Employee data stored as a nested dictionary (Employee ID as the key)
employees = {
    "EMP101": {
        "name": "Aarav Sharma",
        "role": "SDET Lead",
        "department": "QA",
        "skills": ("Python", "Playwright", "API"),
        "is_active": True
    },
    "EMP102": {
        "name": "Priya Verma",
        "role": "Backend Developer",
        "department": "Engineering",
        "skills": ("Java", "Spring Boot", "SQL"),
        "is_active": True
    },
    "EMP103": {
        "name": "Rohan Gupta",
        "role": "DevOps Engineer",
        "department": "Infrastructure",
        "skills": ("Docker", "Jenkins", "AWS"),
        "is_active": False
    }
}

# 1. Loop through all employees and print formatted details
print("--- Active Employees ---")
for emp_id, details in employees.items():
    if details["is_active"]:
        skills_list = ", ".join(details["skills"])
        print(f"{emp_id} | {details['name']} ({details['role']}) - Skills: {skills_list}")

# 2. Look up a specific employee safely
target_id = "EMP102"
emp = employees.get(target_id)
if emp:
    print(f"\nLookup {target_id}: {emp['name']} works in {emp['department']}.")

# 3. Filter employees by skill (e.g., find everyone who knows Python)
print("\n--- Employees with Python ---")
for emp_id, details in employees.items():
    if "Python" in details["skills"]:
        print(f"- {details['name']} ({emp_id})")

