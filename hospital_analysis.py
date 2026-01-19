import csv

# File name
filename = "appointments.csv"

total_patients = 0
show_count = 0
no_show_count = 0
department_count = {}

with open(filename, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_patients += 1

        # Count Show / No-Show
        if row["Status"] == "Show":
            show_count += 1
        else:
            no_show_count += 1

        # Count Department wise patients
        department = row["Department"]
        if department in department_count:
            department_count[department] += 1
        else:
            department_count[department] = 1

# Calculate No-Show Percentage
no_show_percentage = (no_show_count / total_patients) * 100

# Output
print("🏥 HOSPITAL APPOINTMENT ANALYSIS")
print("-" * 35)
print("Total Patients:", total_patients)
print("Show:", show_count)
print("No-Show:", no_show_count)
print(f"No-Show Percentage: {no_show_percentage:.2f}%")

print("\nDepartment-wise Patient Count:")
for dept, count in department_count.items():
    print(dept, ":", count)
