# WHILE LOOP

# A while loop repeats a block of code as long as a condition is True.

# 1. Basic loop
# This loop prints numbers from 0 to 4.
i = 0
while i < 5:
    print("Iteration:", i)
    i += 1  # Increment i to avoid an infinite loop 

# 2. Checking even and odd numbers
# This loop prints whether numbers from 1 to 10 are even or odd.
i = 1
while i <= 10:
    if i % 2 == 0:
        print("Even number:", i)
    else:
        print("Odd number:", i)
    i += 1  # Increment i to avoid an infinite loop     

# 3. Checking divisibility by 3
# This loop prints whether numbers from 1 to 10 are divisible by 3. 
i = 1
while i <= 10:
    if i % 3 == 0:
        print("Divisible by 3:", i)
    else:
        print("Not divisible by 3:", i)
    i += 1  # Increment i to avoid an infinite loop

# 4. Checking divisibility by 5
# This loop prints whether numbers from 1 to 10 are divisible by 5.
i = 1
while i <= 10:  
    if i % 5 == 0:
        print("Divisible by 5:", i)
    else:
        print("Not divisible by 5:", i)
    i += 1  # Increment i to avoid an infinite loop

# 5. While loop with multiple conditions
# This loop checks numbers from 1 to 20 for divisibility by 2 and 3.
i = 1   
while i <= 20:
    if i % 2 == 0 and i % 3 == 0:
        print("Divisible by both 2 and 3:", i)
    elif i % 2 == 0:
        print("Divisible by 2:", i)
    elif i % 3 == 0:
        print("Divisible by 3:", i)
    else:
        print("Not divisible by either 2 or 3:", i)
    i += 1  # Increment i to avoid an infinite loop     

# 6. String examples with while loop
# This loop prints each character in the string "Hello" one by one.
text = "Hello"
i = 0
while i < len(text):
    print("Character:", text[i])
    i += 1  

# 7. Infinite loop example
# This loop will run indefinitely because the condition is always True.
# while True:
#     print("This is an infinite loop!")

# 8. Looping through a list with while loop
# This loop prints each number in the list until it reaches the end.
numbers = [1, 2, 3, 4, 5]
i = 0
while i < len(numbers):
    print("Number:", numbers[i])
    i += 1  # Increment i to avoid an infinite loop 

# 9. Looping through a list to find even and odd numbers
# This loop checks each number in the list and prints whether it is even or odd.
i = 0
while i < len(numbers):
    if numbers[i] % 2 == 0:
        print("Even number:", numbers[i])
    else:
        print("Odd number:", numbers[i])
    i += 1  # Increment i to avoid an infinite loop 

# 10. Looping through a list to find numbers divisible by 4
# This loop checks each number in the list and prints whether it is divisible by 4. 
i = 0
while i < len(numbers):
    if numbers[i] % 4 == 0:
        print("Divisible by 4:", numbers[i])
    else:
        print("Not divisible by 4:", numbers[i])
    i += 1  # Increment i to avoid an infinite loop 

# 11. Looping through a list to find characters in a string
# This loop checks each character in the string and prints whether it is a vowel or consonant.
word = "Python"
i = 0
while i < len(word):
    if word[i] in "aeiouAEIOU":
        print("Vowel:", word[i])
    else:
        print("Consonant:", word[i])
    i += 1  # Increment i to avoid an infinite loop 

# 12. Count characters in a string using while loop
# This loop counts the number of characters in the string "Hello World".
word = "Hello World"
i = 0
count = 0
while i < len(word):
    count += 1
    i += 1  # Increment i to avoid an infinite loop
print("Total characters in the string:", count)

# 13. Count occurrence of characters in a string using while loop
word = "Hello World"
i = 0
count = 0
while i < len(word):
    if word[i] == "l":
        count += 1
    i += 1  # Increment i to avoid an infinite loop
print("Occurrences of 'l' in the string:", count)

# 14. Count occurrence of all characters in a string using while loop
word = "Hello World"
i = 0
char_count = {}
while i < len(word):
    char = word[i]
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
    i += 1  # Increment i to avoid an infinite loop
print("Character occurrences in the string:", char_count)

# 15. Non-repeating characters in a string using while loop
word = "Hello World"
i = 0
non_repeating_chars = []
while i < len(word):
    char = word[i]
    if word.count(char) == 1:
        non_repeating_chars.append(char)
    i += 1  # Increment i to avoid an infinite loop
print("Non-repeating characters in the string:", non_repeating_chars)


# 16. Repeating characters in a string using while loop
word = "Hello World"
i = 0
repeating_chars = []
while i < len(word):
    char = word[i]
    if word.count(char) > 1 and char not in repeating_chars:
        repeating_chars.append(char)
    i += 1  # Increment i to avoid an infinite loop
print("Repeating characters in the string:", repeating_chars)

# 17. Most frequent character in a string using while loop
word = "Hello World"
i = 0
char_count = {}
while i < len(word):
    char = word[i]
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
    i += 1  # Increment i to avoid an infinite loop 

most_frequent_char = max(char_count, key=char_count.get)
print("Most frequent character in the string:", most_frequent_char, "with count:", char_count[most_frequent_char])

# Break Statement
# The break statement is used to exit a loop prematurely when a certain condition is met.

x=1
while x<=10:
    if x==5:
        break  # Exit the loop when x is equal to 5
    print(x)
    x+=1    

# Continue Statement
# The continue statement is used to skip the current iteration of a loop and move to the next

x=1
while x<=10:
    x+=1
    if x==5:
        continue  # Skip the rest of the loop when x is equal to 5
    print(x)    

# Modulo operator using while loop and continue statement
x=1
while x<=10:
    x+=1
    if x%2==0:
        continue  # Skip even numbers
    print(x)  # Print only odd numbers  


# Password system using while loop and break statement
password = ""
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    password = input("Enter password: ")
    attempts += 1

    if password == "admin123":
        print("Access granted!")
        break  # Exit the loop if the correct password is entered

    attempts_left = max_attempts - attempts
    if attempts_left > 0:
        print("Incorrect password. Try again.", "Attempts left:", attempts_left)
    else:
        print("Incorrect password.")
        print("Attempts expired")





