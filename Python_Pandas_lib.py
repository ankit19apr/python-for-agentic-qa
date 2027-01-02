import pandas as pd

df = pd.read_csv("raw_data.csv")

print("\n ---- Raw Data ----")
print(df.head())

# Clean text columns using .str accessor
df["full_name"] = df["full_name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()
df["department"] = df["department"].str.strip().str.upper()

# Save to a new CSV file
df.to_csv("cleaned_data.csv", index=False)

print("File saved successfully!")

print("\n ---- Cleaned Output ----")
print(df)

print("\n ---- Bottom 5 Rows ----")
print(df.tail())
print("\nShape: " , df.shape)

print("\n Columns: ", df.columns)
print(df.info())


# REMOVE Duplicates
print("\n Duplicate Rows: " , df.duplicated().sum())
df = df.drop_duplicates();




# Filter Employees of Mumbai

print("\n ------- Filter Employees of Mumbai --------")
mumbai_emp = df[df["city"] == "Mumbai"]
print(mumbai_emp)

# Filter employees with salary greater than 75,000

print("\n ------- Employees with salary greater than 75,000 --------")
high_salary = df[df["salary"] > 75000]
print(high_salary)

# Filter employees with salary above the company average

print("\n ------- Employees with salary above the company average --------")
high_salary = df[df["salary"] > df["salary"].mean()]
print(high_salary)

# Filter employees with Top-3 highest-paid salaries (sorted)

print("\n ------- Employees with Top-3 highest-paid salaries(sorted) --------")
top_paid = df.nlargest(3, "salary")
print(top_paid)

# Sort by salary (Highest to Lowest)
print("\n ------- Sort by salary (Highest to Lowest) --------")
sorted_df = df.sort_values(by="salary", ascending=False)
print(sorted_df)

# Sort by salary (Lowest to Highest)

print("\n ------- Sort by salary (Lowest to Highest) --------")
sorted_asc = df.sort_values(by="salary", ascending=True)
print(sorted_asc)

import pandas as pd

# # Load the dataset from the CSV file
# df = pd.read_csv("raw_data.csv")

# # Clean the 'city' column so extra spaces or casing don't create duplicate groups
# df["city"] = df["city"].str.strip().str.title()

# 1. Calculate the average (mean) salary for each city
city_avg_salary = df.groupby("city")["salary"].mean()
print("--- Average Salary by City ---")
print(city_avg_salary)

# 2. Calculate the total (sum) salary payout for each city
city_total_salary = df.groupby("city")["salary"].sum()
print("\n--- Total Salary by City ---")
print(city_total_salary)

# 3. Get multiple salary metrics (count, average, min, max) in one summary table
# .reset_index() keeps 'city' as a regular column instead of making it the row index
city_summary = df.groupby("city")["salary"].agg(["count", "mean", "min", "max"]).reset_index()
print("\n--- Full Salary Summary by City ---")
print(city_summary)

# Group by department and count non-null employee IDs
dept_counts_df = df.groupby("department")["emp_id"].count().reset_index(name="employee_count")
print(dept_counts_df)

import pandas as pd

# 1. Load the raw dataset
df = pd.read_csv("raw_data.csv")

# 2. Clean text columns (remove extra spaces and standardize casing)
# .replace(r"\s+", " ", regex=True) also fixes multiple spaces inside 'amit   singh'
df["full_name"] = df["full_name"].str.strip().str.replace(r"\s+", " ", regex=True).str.title()
df["city"] = df["city"].str.strip().str.title()
df["department"] = df["department"].str.strip().str.upper()

# 3. Sort the cleaned data in descending order by salary (Highest to Lowest)
df_sorted = df.sort_values(by="salary", ascending=False)

# 4. Export the sorted, cleaned DataFrame to a new CSV file
df_sorted.to_csv("cleaned_data.csv", index=False)

print("Cleaned and sorted data exported to cleaned_data.csv!")
print(df_sorted)s
