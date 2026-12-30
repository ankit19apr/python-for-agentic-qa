# Functions are reusable blocks of code.
# The def keyword defines a function, and return sends a value back to the caller.

# This function takes no arguments and performs two print operations when called.
def greet():
    print("Hello Python learners")
    print(" Lets learn functions")

# Calling a function by its name executes the code inside its body.
greet()

# name is a parameter: a placeholder for a value supplied when the function is called.
def welcome(name):
    print("Welcome to Python world", name)

# "ankit" is the argument passed to the name parameter.
welcome("ankit")

# num1 and num2 are parameters that receive the two values passed to this function.
def add(num1, num2):
   # The expressions inside the print calls are evaluated before their results are displayed.
   print("Addition :", num1+num2)
   print("Subtraction :", num1-num2)
   print("Multiplication :", num1*num2)

# The arguments 20 and 30 are assigned to num1 and num2 respectively.
add(20,30)

# calc returns the product instead of printing it, so its result can be reused.
def calc( a,b):
    return a*b

# The returned product is stored in Multiplication for later use.
Multiplication = calc(10,20)
print(Multiplication)

# This function receives x, doubles it, and returns the new value.
def multiply(x):
    return x*2

# Inner function calls are evaluated first:
# calc(20,30) returns 600, and that value is passed to multiply as x.
result = multiply(calc(20,30))
print(result)

def stats(nums):

    return min(nums), max(nums), sum(nums)/len(nums)

print(stats([10,20,30]))
