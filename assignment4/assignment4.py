import pandas as pd

# ============================================================
# Task 1: Create and manipulate DataFrames
# ============================================================

# 1a. Create DataFrame from dictionary
task1_data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
task1_data_frame = pd.DataFrame(task1_data)
print("task1_data_frame:")
print(task1_data_frame)
print()

# 1b. Add a Salary column (on a copy)
task1_with_salary = task1_data_frame.copy()
task1_with_salary['Salary'] = [70000, 80000, 90000]
print("task1_with_salary:")
print(task1_with_salary)
print()

# 1c. Increment Age by 1 (on a copy)
task1_older = task1_with_salary.copy()
task1_older['Age'] = task1_older['Age'] + 1
print("task1_older:")
print(task1_older)
print()

# 1d. Save to CSV without index
task1_older.to_csv("employees.csv", index=False)
print("Saved task1_older to employees.csv")
print()

# ============================================================
# Task 2: Load CSV and JSON, combine
# ============================================================

# 2a. Read CSV
task2_employees = pd.read_csv("employees.csv")
print("task2_employees:")
print(task2_employees)
print()

# 2b. Read JSON (additional_employees.json must exist alongside this file)
json_employees = pd.read_json("additional_employees.json")
print("json_employees:")
print(json_employees)
print()

# 2c. Combine
more_employees = pd.concat([task2_employees, json_employees], ignore_index=True)
print("more_employees:")
print(more_employees)
print()

# ============================================================
# Task 3: Inspection
# ============================================================

first_three = more_employees.head(3)
print("first_three:")
print(first_three)
print()

last_two = more_employees.tail(2)
print("last_two:")
print(last_two)
print()

employee_shape = more_employees.shape
print(f"employee_shape: {employee_shape}")
print()

print("more_employees.info():")
more_employees.info()
print()

# ============================================================
# Task 4: Data cleaning
# ============================================================

# 4a. Read dirty data
dirty_data = pd.read_csv("dirty_data.csv")
print("dirty_data:")
print(dirty_data)
print()

# 4b. Make a working copy
clean_data = dirty_data.copy()

# 4c. Drop duplicates
clean_data.drop_duplicates(inplace=True)
print("after drop_duplicates:")
print(clean_data)
print()

# 4d. Convert Age to numeric (coerces non-numeric to NaN)
clean_data['Age'] = pd.to_numeric(clean_data['Age'], errors='coerce')

# 4e. Convert Salary to numeric, replacing placeholders first
clean_data['Salary'] = clean_data['Salary'].replace(['unknown', 'n/a'], pd.NA)
clean_data['Salary'] = pd.to_numeric(clean_data['Salary'], errors='coerce')
print("after numeric conversions:")
print(clean_data)
print()

# 4f. Fill missing numeric values: Age with mean, Salary with median
clean_data['Age'] = clean_data['Age'].fillna(clean_data['Age'].mean())
clean_data['Salary'] = clean_data['Salary'].fillna(clean_data['Salary'].median())
print("after fillna:")
print(clean_data)
print()

# 4g. Convert Hire Date to datetime (format='mixed' handles all three date formats)
clean_data['Hire Date'] = pd.to_datetime(
    clean_data['Hire Date'], format='mixed', errors='coerce'
)

# 4h. Strip whitespace and uppercase Name and Department
clean_data['Name'] = clean_data['Name'].str.strip().str.upper()
clean_data['Department'] = clean_data['Department'].str.strip().str.upper()
print("final clean_data:")
print(clean_data)
print()