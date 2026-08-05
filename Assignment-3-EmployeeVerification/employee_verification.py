import pandas as pd
import os

# Get the current script directory
script_dir = os.path.dirname(os.path.abspath(__file__))

# Read employee CSV
csv_path = os.path.join(script_dir, "employees.csv")
data = pd.read_csv(csv_path)

# Filter employees
filtered = data[
    (data["Experience"] > 5) &
    (data["Department"] == "IT") &
    (data["Status"] == "Active")
]

# Store matching records in Python Dictionary
employee_dict = {}

for _, row in filtered.iterrows():

    if row["Salary"] > 600000:

        employee_dict[row["ID"]] = {
            "Name": row["Name"],
            "Department": row["Department"],
            "Experience": row["Experience"],
            "Salary": row["Salary"],
            "Status": row["Status"]
        }

# Print statistics
count = len(employee_dict)
average_salary = filtered["Salary"].mean()

highest_salary_employee = filtered.loc[filtered["Salary"].idxmax()]

print("Number of Employees :", count)
print("Average Salary :", average_salary)
print(
    "Highest Salary Employee :",
    highest_salary_employee["Name"],
    highest_salary_employee["Salary"]
)

# Save Report
report = pd.DataFrame(employee_dict).T

report_path = os.path.join(script_dir, "employee_report.csv")
report.to_csv(report_path)

print("\nEmployee Dictionary")
print(employee_dict)

print("\nCSV Report Generated Successfully")