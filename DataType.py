# Learning data types in Python
# there are various data types in Python, including:
# 1. Numeric types: int, float, complex 
# 2. Sequence types: list, tuple, range
# 3. Text type: str
# 4. Set types: set, frozenset
# 5. Mapping type: dict



age = 25 # int
print("Age:", age)
print("Age data type:", type(age))

height = 5.9 # float
print("Height:", height)
print("Height data type:", type(height))

population = 3 + 4j # complex
print("Population:", population)
print("Population data type:", type(population))

is_Salary_Paid = True # bool
print("Is Salary Paid:", is_Salary_Paid)
print("Is Salary Paid data type:", type(is_Salary_Paid))

is_Eligible_for_Promotion = False # bool
print("Is Eligible for Promotion:", is_Eligible_for_Promotion)
print("Is Eligible for Promotion data type:", type(is_Eligible_for_Promotion))

customer_name = "John Doe" # str
print("Customer Name:", customer_name)
print("Customer Name data type:", type(customer_name))

employee_ids = [101, 102, 103] # list
print("Employee IDs:", employee_ids)
print("Employee IDs data type:", type(employee_ids))

employee_ids_tuple = (101, 102, 103) # tuple
print("Employee IDs Tuple:", employee_ids_tuple)
print("Employee IDs Tuple data type:", type(employee_ids_tuple))

employee_ids_range = range(11) # range
print("Employee IDs Range:", list(employee_ids_range))
print("Employee IDs Range data type:", type(employee_ids_range))

employee_ids_range = range(1, 11) # range
print("Employee IDs Range:", list(employee_ids_range))
print("Employee IDs Range data type:", type(employee_ids_range))


employee_ids_range = range(1, 11, 2) # range
print("Employee IDs Range:", list(employee_ids_range))
print("Employee IDs Range data type:", type(employee_ids_range))

employee_ids_set = {101, 102, 103} # set
print("Employee IDs Set:", employee_ids_set)
print("Employee IDs Set data type:", type(employee_ids_set))

employee_ids_frozenset = frozenset([101, 102, 103]) # frozenset
print("Employee IDs Frozenset:", employee_ids_frozenset)
print("Employee IDs Frozenset data type:", type(employee_ids_frozenset))

employee_salary_dict = {"John": 50000, "Jane": 60000} # dict
print("Employee Salary Dictionary:", employee_salary_dict)
print("Employee Salary Dictionary data type:", type(employee_salary_dict))

remarks  = None # NoneType
print("None Value:", remarks)
print("None Value data type:", type(remarks))