# FOR LOOP

# A for loop repeats a block of code once for each value produced by range().
# i is the loop variable; it receives a new value during every iteration.

# 1. Basic loop
# range(stop) produces 0 through stop - 1.
for i in range(5):
    print("Iteration:", i)

# range(start, stop) includes start and excludes stop.
for i in range(1, 11):
    print("Iteration:", i)

# range(start, stop, step) advances i by the given step.
# This loop prints only odd numbers from 1 to 9.
for i in range(1, 11, 2):
    print("Iteration:", i)

# A negative step counts backward.
# 10 is included, while 0 (the exclusive stop) is not.
for i in range(10, 0, -1):
    print("Iteration:", i)

# 2. Checking even and odd numbers
# The modulus operator (%) gives the remainder after division.
# A remainder of 0 means i is evenly divisible by 2.
for i in range(1, 11):
    if i % 2 == 0:
        print("Even number:", i)
    else:
        print("Odd number:", i)

# 3. Checking divisibility by 3
# The else block runs for numbers whose remainder after division by 3 is not 0.
for i in range(1, 11):
    if i % 3 == 0:
        print("Divisible by 3:", i)
    else:
        print("Not divisible by 3:", i)

# 4. Checking divisibility by 5
for i in range(1, 11):
    if i % 5 == 0:
        print("Divisible by 5:", i)
    else:
        print("Not divisible by 5:", i)

# 5. Checking divisibility by 2 and 3
# and requires both conditions to be True.
# elif is checked only when earlier if/elif conditions were False.
for i in range(1, 21):
    if i % 2 == 0 and i % 3 == 0:
        print("Divisible by both 2 and 3:", i)
    elif i % 2 == 0:
        print("Divisible by 2:", i)
    elif i % 3 == 0:
        print("Divisible by 3:", i)
    else:
        print("Not divisible by either 2 or 3:", i)

# 6. Checking divisibility by 4 and 6
# This example gives priority to numbers divisible by both values.
# Numbers divisible by only one value are handled by the elif branches.
for i in range(1, 21):
    if i % 4 == 0 and i % 6 == 0:
        print("Divisible by both 4 and 6:", i)
    elif i % 4 == 0:
        print("Divisible by 4:", i)
    elif i % 6 == 0:
        print("Divisible by 6:", i)
    else:
        print("Not divisible by either 4 or 6:", i)


word = "Python"
# 7. Looping through each character in a string
for char in word:
    print("Character:", char)

# Looping through each character to find vowels and consonants
for char in word:
    if char in "aeiouAEIOU":
        print("Vowel:", char)
    else:
        print("Consonant:", char)

# 8. Looping through each character in a string to find vowels, consonants, and non-letter characters
for char in word:
    if char in "aeiouAEIOU":
        print("Vowel:", char)
    elif char in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ":
        print("Consonant:", char)
    else:
        print("Not a letter:", char)

# 9. Lopping through List of numbers to find even and odd numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in numbers:
    if num % 2 == 0:
        print("Even number:", num)
    else:
        print("Odd number:", num)   

# 10. Looping through List of numbers to find numbers divisible by 3 and 5
for num in numbers:
    if num % 3 == 0 and num % 5 == 0:
        print("Divisible by both 3 and 5:", num)
    elif num % 3 == 0:
        print("Divisible by 3:", num)
    elif num % 5 == 0:
        print("Divisible by 5:", num)
    else:
        print("Not divisible by either 3 or 5:", num)

# 11. Looping through List of numbers to find numbers divisible by 2 and 3
for num in numbers:
    if num % 2 == 0 and num % 3 == 0:
        print("Divisible by both 2 and 3:", num)
    elif num % 2 == 0:
        print("Divisible by 2:", num)
    elif num % 3 == 0:
        print("Divisible by 3:", num)
    else:
        print("Not divisible by either 2 or 3:", num)

# 12. Looping through tuple of numbers to find even and odd numbers
numbers_tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
for num in numbers_tuple:
    if num % 2 == 0:
        print("Even number:", num)
    else:
        print("Odd number:", num)   

# 13. Looping through tuple of numbers to find numbers divisible by 3 and 5
for num in numbers_tuple:   
    if num % 3 == 0 and num % 5 == 0:
        print("Divisible by both 3 and 5:", num)
    elif num % 3 == 0:
        print("Divisible by 3:", num)
    elif num % 5 == 0:
        print("Divisible by 5:", num)
    else:
        print("Not divisible by either 3 or 5:", num)

# 14. Looping through dictionary of numbers to find even and odd numbers
numbers_dict = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
for num, name in numbers_dict.items():
    if num % 2 == 0:
        print("Even number:", num, "-", name)
    else:
        print("Odd number:", num, "-", name)

# 15. Looping through Dictionary of employee salaries to find employees with salary greater than 50000
employee_salaries = {"John": 50000, "Jane": 60000, "Jim": 70000, "Jill": 80000, "Jack": 90000}
for employee, salary in employee_salaries.items():
    if salary > 50000:
        print("Employee with salary greater than 50000:", employee, "-", salary)
    else:
        print("Employee with salary less than or equal to 50000:", employee, "-", salary)   

# 16. Looping through Dictionary of employee salaries to find employees with salary less than or equal to 50000
for employee, salary in employee_salaries.items():
    if salary <= 50000:
        print("Employee with salary less than or equal to 50000:", employee, "-", salary)
    else:
        print("Employee with salary greater than 50000:", employee, "-", salary)    


# Extract last digits from list of IDs and print them
ids = ["EMP-12345", "EMP-67890", "EMP-54321", "EMP-98765", "EMP-43210"]
for id in ids:
    last_digit = id[-5:]  # Extract the last 5 characters of the ID
    print("Last digit of ID", id, "is", last_digit)


# Clean City names

cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
cleaned_cities = []
for city in cities:
    cleaned_city = city.strip().title()  # Remove leading/trailing whitespace and capitalize each word
    cleaned_cities.append(cleaned_city)
print("Cleaned City names:", cleaned_cities)
