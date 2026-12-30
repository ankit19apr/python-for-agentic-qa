# Create Lists

fruits = ["Apple", "Banana", "Mango"]

#Indexing

print (fruits[0])
print (fruits[1])

# Update list

fruits[1] = "Orange"

print (fruits)


# Add items

fruits.append("Grapes")
fruits.insert(1, "Papaya")
print(fruits)


#Remove items

fruits.remove("Mango")
fruits.pop(0)
print(fruits)

# Slicing

nums = [10,20,30,40,50]
print(nums[1:3])
print(nums[-3:])

#Looping in list

for f in fruits:
    print("Fruit:", f)