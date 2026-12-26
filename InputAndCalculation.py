# Input and Type casting

name = input("Enter your name: ")
print("Hello, " + name + "! Welcome to Python Programming.")

#below is an example of type casting in Python. 
# The input() function returns a string, 
# so we need to convert it to an integer using int() 
# before performing arithmetic operations.
age = int(input("Enter your age: "))
print("You are " + str(age) + " years old.")


# Total Sales Calculator

product = input("Product Name: ")
quantity = int(input("Enter quantity sold: "))
price_per_unit = float(input("Enter price per unit: "))

total_sales = quantity * price_per_unit

print("Product:", product)
print("Total Sales Amount =", total_sales)