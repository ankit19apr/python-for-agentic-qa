# STRING METHODS

text1 = "        Hello Python learners    "
print("Original text1:", text1)

#Remove leading and trailing whitespace using strip() method
print("Text1 after removing whitespace:", text1.strip())

#Convert to uppercase using upper() method
print("Text1 in uppercase:", text1.upper().strip())

#Convert to lowercase using lower() method
print("Text1 in lowercase:", text1.lower().strip())

#Convert to title case using title() method
print("Text1 in title case:", text1.title().strip())

# Replace a substring using replace() method
print("Replace 'Python' with 'Java':", text1.replace("Python", "Java").strip())

# Check if the string starts with a specific substring using startswith() method
print("Does text1 start with 'Hello'? :", text1.strip().startswith("Hello"))

# Check if the string ends with a specific substring using endswith() method
print("Does text1 end with 'learners'? :", text1.strip().endswith("learners"))

# Check if the string contains a specific substring using 'in' keyword
print("Does text1 contain 'Python'? :", "Python" in text1)

# Split the string into a list of words using split() method
print("Split text1 into words:", text1.strip().split())     

# Join a list of words into a string using join() method
words = ["Python", "is", "fun"]
print("Join words into a string:", " ".join(words))

# Check if the string is alphanumeric using isalnum() method
text2 = "Python3"   
print("Is text2 alphanumeric?:", text2.isalnum())

# Check if the string is alphabetic using isalpha() method
text3 = "Python"
print("Is text3 alphabetic?:", text3.isalpha())

# Check if the string is numeric using isnumeric() method
text4 = "12345" 
print("Is text4 numeric?:", text4.isnumeric())

# Check if the string is whitespace using isspace() method
text5 = "   "
print("Is text5 whitespace?:", text5.isspace())

# Check if the string is in title case using istitle() method
text6 = "Hello Python Learners" 
print("Is text6 in title case?:", text6.istitle())

# Check if the string is in uppercase using isupper() method
text7 = "HELLO PYTHON"  
print("Is text7 in uppercase?:", text7.isupper())

# Check if the string is in lowercase using islower() method
text8 = "hello python"
print("Is text8 in lowercase?:", text8.islower())

# Check if the string is a valid identifier using isidentifier() method
text9 = "Python_Learner"    
print("Is text9 a valid identifier?:", text9.isidentifier())

# Check if the string is printable using isprintable() method
text10 = "Hello\nPython"
print("Is text10 printable?:", text10.isprintable())

# Check if the string is a decimal number using isdecimal() method
text11 = "12345"    
print("Is text11 a decimal number?:", text11.isdecimal())

# Check if the string is a digit using isdigit() method
text12 = "12345"
print("Is text12 a digit?:", text12.isdigit())

# Check if the string is a valid Python keyword using keyword.iskeyword() method
import keyword
import re
text13 = "for"
print("Is text13 a valid Python keyword?:", keyword.iskeyword(text13))

# Count the number of occurrences of a substring using count() method
text14 = "Python is fun. Python is easy to learn."
print("Number of occurrences of 'Python' in text14:", text14.count("Python"))

# Find the index of the first occurrence of a substring using find() method
text15 = "Python is fun. Python is easy to learn."
print("Index of first occurrence of 'Python' in text15:", text15.find("Python"))

# Find the index of the last occurrence of a substring using rfind() method
text16 = "Python is fun. Python is easy to learn."
print("Index of last occurrence of 'Python' in text16:", text16.rfind("Python"))

# Find the index of the last occurrence of 'Python' in text16
print("Index of last occurrence of 'Python' in text16:", text16.rfind("Python"))

# Count the number of occurances of "P" in text16
print("Number of occurrences of 'P' in text16:", text16.count("P"))

#Find the index of the first occurrence of "P" in text16
print("Index of first occurrence of 'P' in text16:", text16.find("P"))


# Check if the string is a valid email address using regex

text17 = "example@example.com"
email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
print("Is text17 a valid email address?:", bool(re.match(email_pattern, text17)))

# Check if the string is a valid URL using regex
text18 = "https://www.example.com"
url_pattern = r"^(https?://)?([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})(/[^\s]*)?$"
print("Is text18 a valid URL?:", bool(re.match(url_pattern, text18)))

# Check if the string is a valid phone number using regex
text19 = "+1-123-456-7890"
phone_pattern = r"^\+?[1-9]\d{1,14}$"
print("Is text19 a valid phone number?:", bool(re.match(phone_pattern, text19)))

# Check if the string is a valid date using regex
text20 = "2023-06-15"
date_pattern = r"^\d{4}-\d{2}-\d{2}$"
print("Is text20 a valid date?:", bool(re.match(date_pattern, text20)))

# Check if the string is a valid time using regex
text21 = "14:30:00"
time_pattern = r"^(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d$"
print("Is text21 a valid time?:", bool(re.match(time_pattern, text21)))

# Check if the string is a valid IPv4 address using regex
text22 = "192.168.1.1"
ipv4_pattern = r"^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$"
print("Is text22 a valid IPv4 address?:", bool(re.match(ipv4_pattern, text22))) 

# Extract domain name from email address
text17 = "example@example.com"
domain = text17.split("@")[1]
print("Domain name:", domain)

# Extract username from email address
username = text17.split("@")[0]
print("Username:", username)    

# Check if the string is a valid credit card number using regex
text23 = "1234-5678-9012-3456"
credit_card_pattern = r"^\d{4}-\d{4}-\d{4}-\d{4}$"
print("Is text23 a valid credit card number?:", bool(re.match(credit_card_pattern, text23)))

# Check if the string is a valid postal code using regex
text24 = "12345"
postal_code_pattern = r"^\d{5}$"
print("Is text24 a valid postal code?:", bool(re.match(postal_code_pattern, text24)))

