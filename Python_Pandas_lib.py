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


