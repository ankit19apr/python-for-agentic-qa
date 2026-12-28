# Nested If-Else with Multiple Conditions

age = 20
if age >= 18:
    print("You are eligible to vote.")
    if age >= 21:
        print("You are also eligible to drink alcohol.")
    else:
        print("You are not eligible to drink alcohol yet.")
elif age < 18 and age >= 0:
    print("You are not eligible to vote yet.")
    if age >= 16:
        print("You are eligible for a driver's license.")
    else:
        print("You are not eligible for a driver's license yet.")
else:
    print("Invalid age.")