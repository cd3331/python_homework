import csv

# Read employees.csv into a list of lists
with open("../csv/employees.csv", "r") as f:
    reader = csv.reader(f)
    rows = list(reader)

# List comprehension: full names, skipping the header row (index 0)
names = [f"{row[1]} {row[2]}" for row in rows[1:]]
print(names)

# List comprehension: only names containing the letter "e"
names_with_e = [name for name in names if "e" in name]
print(names_with_e)