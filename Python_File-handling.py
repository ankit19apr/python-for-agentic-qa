# File handling

import csv
#1. Reading full file

with open("sample.txt", "r") as f:
    print(f.read().title())


#2. read line by line

with open("sample.txt", "r") as f:
    for line in f:
        print(line.title().strip())


#3. Writing (Overwrite)

with open("notes.txt", "w") as f:
    f.write("Day 20 - File handling\n")
    f.write("Learning read and write.\n")


#4. Appending new content in file

with open("notes.txt", "a") as f:
    f.write("Appending new line.\n")
    

with open("notes.txt", "r") as f:
    print(f.read())


# Cleaning data in file

cleaned = []

with open ("sample.txt", "r") as f:
    for line in f:
        cleaned.append(line.strip().title())

with open("Cleaned_output.txt", "w") as f:
    for city in cleaned:
        f.write(city + "\n")


#Read CSV file

# 1. Read full rows of file
with open("data.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)


# 2. Read and print each row as a dictionary
with open("data.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"{row["name"]} - {row["role"]} - {row["city"]}")


# 3. Append a new employee without overwriting
new_employee = ["107", "Kabir Singh", "Frontend Developer", "Engineering", "1550000", "Bengaluru"]
with open("data.csv", "a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(new_employee)        


# Cleaned CSV

import csv

cleaned_rows = []

with open("raw_employees.csv", "r", newline="") as f:
    reader = csv.reader(f)
    
    # Clean the header row (strip spaces from every column name)
    raw_headers = next(reader)
    headers = [col.strip() for col in raw_headers]
    
    for row in reader:
        # 1. Strip spaces from every cell in the row
        clean_row = [cell.strip() for cell in row]
        
        # 2. Skip completely empty rows
        if not any(clean_row):
            continue
            
        # 3. Standardize capitalization (Title Case for names, roles, departments, cities)
        clean_row[1] = clean_row[1].title()  # name
        clean_row[2] = clean_row[2].title()  # role
        clean_row[3] = clean_row[3].title()  # department
        clean_row[5] = clean_row[5].title()  # city
        
        cleaned_rows.append(clean_row)

# Write the cleaned data to a brand-new CSV file
with open("cleaned_employees.csv", "w", newline="") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(headers)
    writer.writerows(cleaned_rows)

print(f"Cleaned {len(cleaned_rows)} rows and saved to cleaned_employees.csv!")

