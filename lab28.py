import pandas as pd

print("----------------------------------------")
print("    EMPLOYEE RECORD MANAGEMENT SYSTEM   ")
print("----------------------------------------")

emp_data = {
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [55000, 48000, 62000, 51000, 45000]
}

df = pd.DataFrame(emp_data)

print("\n--- 1. Employee Table ---")
print(df.to_string(index=False))

print("\n--- 2. Basic DataFrame Information ---")
print("Shape (Rows, Columns):", df.shape)
print("Column Names         :", list(df.columns))
print("\nFirst 3 Rows:")
print(df.head(3).to_string(index=False))

print("\n--- 3. Salary Summary & Bonus Column ---")
print(f"Average Salary: {df['Salary'].mean():.2f}")
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary :", df["Salary"].min())

df["Bonus"] = df["Salary"] * 0.10
print("\nUpdated Table with 10% Bonus:")
print(df.to_string(index=False))

dept = input("\nEnter Department to search (IT / HR / Finance): ")
filtered = df[df["Department"] == dept]

print(f"\n--- Employees in '{dept}' Department ---")
if len(filtered) > 0:
    print(filtered.to_string(index=False))
else:
    print("No employees found in this department.")
print("----------------------------------------")