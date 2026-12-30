# 1. Create a set (duplicates are automatically removed)
browsers = {"chromium", "firefox", "webkit", "chromium"}
print("Unique Browsers:", browsers)  # Output: {'chromium', 'firefox', 'webkit'}

# Note: An empty set MUST use set(), because {} creates an empty dictionary
empty_set = set()

# 2. Add and remove items
browsers.add("edge")
browsers.discard("webkit")  # Safe removal (does NOT raise an error if missing)
# browsers.remove("safari") # Raises KeyError if the item does not exist

# 3. Remove duplicates from a list quickly
raw_status_codes = [200, 201, 200, 404, 500, 201]
unique_codes = set(raw_status_codes)
print("Unique Status Codes:", unique_codes)

# 4. Set Operations (Comparing two sets)
qa_skills = {"Python", "Playwright", "SQL", "Git"}
dev_skills = {"Python", "Java", "SQL", "Docker"}

print("\nCommon Skills (Intersection):", qa_skills & dev_skills)       # {'Python', 'SQL'}
print("All Combined Skills (Union):", qa_skills | dev_skills)        # All unique skills across both
print("Only in QA (Difference):", qa_skills - dev_skills)            # {'Playwright', 'Git'}
print("Unique to Either (Symmetric Diff):", qa_skills ^ dev_skills)  # {'Playwright', 'Git', 'Java', 'Docker'}

# 5. Fast membership check
if "Playwright" in qa_skills:
    print("\nPlaywright is required for QA.")


# Employee data with sets for unique skills
employees = {
    "EMP101": {"name": "Aarav", "department": "QA", "skills": {"Python", "Playwright", "SQL"}},
    "EMP102": {"name": "Priya", "department": "Engineering", "skills": {"Java", "SQL", "Docker"}},
    "EMP103": {"name": "Rohan", "department": "QA", "skills": {"Python", "Selenium", "Git"}},
    "EMP104": {"name": "Neha", "department": "DevOps", "skills": {"Docker", "AWS", "Python"}},
}

# 1. Extract all unique departments across the company (Set Comprehension)
unique_departments = {emp["department"] for emp in employees.values()}
print("Unique Departments:", unique_departments)

# 2. Collect all unique skills available across the entire team
all_team_skills = set()
for emp in employees.values():
    all_team_skills.update(emp["skills"])
print("All Team Skills:", all_team_skills)

# 3. Compare two employees' skill sets
aarav_skills = employees["EMP101"]["skills"]
rohan_skills = employees["EMP103"]["skills"]

print("\nShared Skills (Aarav & Rohan):", aarav_skills & rohan_skills)
print("Skills Aarav has that Rohan lacks:", aarav_skills - rohan_skills)

# 4. Find missing mandatory skills for a QA role
required_qa_skills = {"Python", "Playwright", "Git"}
for emp_id, details in employees.items():
    if details["department"] == "QA":
        missing = required_qa_skills - details["skills"]
        print(f"{details['name']} ({emp_id}) missing QA skills: {missing or 'None'}")
