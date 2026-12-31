import numpy as np

print("\n ---- Creating array ----")
arr = np.array([10, 20, 30, 40])
print(arr)

print("\n ----Finding avaerage of array----")
print("Average:", np.mean(arr))

print("\n----- Indexing and Slicing -----")
print(arr[1])
print(arr[0:2])


print("\n ---- Vectorised Operations -----")

print(arr + 10)
print(arr * 2)
print(arr ** 2)

print("\n ---- NumPy Functions ----")
print("\n ----Finding avaerage of array----")
print("Average:", arr.mean())
print("\n ----Finding Sum of array----")
print("Sum:", arr.sum())
print("\n ----Finding MIN and MAX in Array----")
print("MIN & MAX:", arr.min(),"&", arr.max())


print("\n ---- Data Cleaning Examples ----")
data = np.array([10, -20, 30, -40, 50])
clean = data[data >= 15] # comparison operator >=
print("Cleaned: ", clean)

marks = np.array([80, 90, -1, 75, -1, 60])
marks[marks == -1] = marks[marks != -1].mean(); # where marks are -1 , 
#replace them with the mean of all where marks are not -1.

print("Filled and replaced -1 or missing :", marks)



print("\n ------ Cleaning unwanted spaces and letter cases in cities array ------")
cities = np.array(["  mumbai ", "PUNE",  "Delhi  ", "mUmBaI "])

cities = np.char.strip(cities)
cities = np.char.title(cities)

print(cities)

print("\n --- Cleaning unwanted with strip----")
import numpy as np
from numpy.char import strip, title

cities = np.array(["  shimla ", "CHANDIGARH", "Manali  ", "mUmBaI "])
cleaned_cities = title(strip(cities))

print(cleaned_cities)
# Output: ['Shimla' 'Chandigarh' 'Manali' 'Mumbai']

