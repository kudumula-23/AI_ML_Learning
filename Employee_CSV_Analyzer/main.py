

import csv
import os
import sys

folder_path = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(folder_path, "employees.csv")

employees = []

# Step 1: Read CSV file with error handling
try:
    with open(csv_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            employees.append(row)

except FileNotFoundError:
    print("Error: employees.csv file not found.")
    sys.exit()

except Exception as e:
    print("Something went wrong:", e)
    sys.exit()

# Step 2: Check employee records
if not employees:
    print("No employee records found.")
    sys.exit()

# Step 3: Calculate total employees
total_employees = len(employees)

# Step 4: Calculate total salary
total_salary = 0

for employee in employees:
    total_salary += int(employee["Salary"])

# Step 5: Calculate salary statistics
average_salary = total_salary / total_employees

highest_salary = max(int(employee["Salary"]) for employee in employees)
lowest_salary = min(int(employee["Salary"]) for employee in employees)

# Step 6: Display employee details
print("\nEMPLOYEE DETAILS")

for employee in employees:
    print("--------------------")
    print("Name:", employee["Name"])
    print("Department:", employee["Department"])
    print("Salary:", employee["Salary"])

# Step 7: Display summary
print("\nEMPLOYEE SUMMARY")
print("--------------------")
print("Total Employees:", total_employees)
print("Total Salary:", total_salary)
print("Average Salary:", average_salary)
print("Highest Salary:", highest_salary)
print("Lowest Salary:", lowest_salary)

# Step 8: Save report
report_path = os.path.join(folder_path, "report.txt")

with open(report_path, "w") as file:
    file.write("EMPLOYEE SUMMARY\n")
    file.write("--------------------\n")
    file.write(f"Total Employees: {total_employees}\n")
    file.write(f"Total Salary: {total_salary}\n")
    file.write(f"Average Salary: {average_salary}\n")
    file.write(f"Highest Salary: {highest_salary}\n")
    file.write(f"Lowest Salary: {lowest_salary}\n")

print("\nReport saved successfully!")
