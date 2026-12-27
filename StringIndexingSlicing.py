# String Indexing

name = "John Doe"
print(name[0])  # Output: J
print(name[1])  # Output: o
print(name[2])  # Output: h
print(name[3])  # Output: n
print(name[4])  # Output:  
print(name[5])  # Output: D
print(name[6])  # Output: o
print(name[7])  # Output: e

print(name[-1])  # Output: e
print(name[-2])  # Output: o
print(name[-3])  # Output: D
print(name[-4])  # Output:
print(name[-5])  # Output: n
print(name[-6])  # Output: h
print(name[-7])  # Output: o
print(name[-8])  # Output: J

# String Slicing

# explain below slicing examples with comments
product = "Laptop Pro 2027"

# Slicing syntax: string[start:end:step]
# below are some examples of string slicing in Python.
#below examples demonstrate how to extract substrings from a string using slicing.

print(product[0:3])  # Output: Lap
print(product[3:6])  # Output: top
print(product[:3])   # Output: Lap
print(product[3:])   # Output: top
print(product[-3:])  # Output: 027
print(product[:-3])  # Output: Laptop Pro
print(product[::2])  # Output: Lpo o2
print(product[1::2])  # Output: at r27