import csv
import matplotlib.pyplot as plt

filename = "appointments.csv"

show_count = 0
no_show_count = 0
department_count = {}

with open(filename, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Show / No-Show count
        if row["Status"] == "Show":
            show_count += 1
        else:
            no_show_count += 1

        # Department count
        dept = row["Department"]
        if dept in department_count:
            department_count[dept] += 1
        else:
            department_count[dept] = 1

# ---------- GRAPH 1: Show vs No-Show ----------
status = ["Show", "No-Show"]
counts = [show_count, no_show_count]

plt.figure()
plt.bar(status, counts)
plt.title("Appointment Status Analysis")
plt.xlabel("Status")
plt.ylabel("Number of Patients")
plt.show()

# ---------- GRAPH 2: Department-wise Patients ----------
departments = list(department_count.keys())
dept_counts = list(department_count.values())

plt.figure()
plt.bar(departments, dept_counts)
plt.title("Department-wise Patient Distribution")
plt.xlabel("Department")
plt.ylabel("Number of Patients")
plt.xticks(rotation=45)
plt.show()
